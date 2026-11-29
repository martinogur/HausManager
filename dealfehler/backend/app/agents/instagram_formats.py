"""Instagram Reels & Story Agent: ergänzt starke Deals um eine Story und ein Reel.

Voraussetzungen je Deal: Status `freigegeben`/`geplant`, Score ≥ INSTAGRAM_FORMATS_MIN_SCORE (Standard 80)
und ein bereits eingeplanter (bzw. veröffentlichter) Instagram-Post, der die Compliance bestanden hat.

* Story: Grafik 9:16 (enthält „ANZEIGE“ und „Preis Stand“); die Caption wird nur für die
  Compliance-Prüfung gespeichert – Instagram zeigt bei Stories keinen Text an.
* Reel: MP4-Slideshow über `render_reel_mp4` (nur wenn ffmpeg installiert ist), Caption wie beim Post
  mit Hinweis „Link in Bio“.

Planung: Reels und Stories zählen gegen dasselbe Instagram-Tageslimit wie Posts. Zusätzlich gilt für
Stories ein eigenes Kontingent (INSTAGRAM_STORIES_PER_DAY, Standard 3). Mit
INSTAGRAM_STORIES_SEPARATE_QUOTA=true zählen Stories nur gegen ihr eigenes Kontingent.
Instagram verlangt öffentliche https-Medien-URLs (S3/CDN) – ohne diese wird nur im DRY_RUN geplant.
"""
from __future__ import annotations

import logging
import os
import random
import shutil
from datetime import timedelta

from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.agents.base import Agent, AgentContext
from app.agents.pipeline import deal_label, run_compliance
from app.config import get_settings
from app.creative import captions as cap
from app.creative.render import SIZES, CreativeData, render_png, render_reel_mp4
from app.domain import frequency as freq
from app.domain.dedup import content_hash
from app.domain.status import transition
from app.domain.timeutil import aware, fmt_eur, fmt_local
from app.models import ComplianceCheck, Deal, MediaAsset, Platform, PlatformState, Publication
from app.models import DealStatus as S
from app.models import PublicationStatus as PS
from app.ops import log_error
from app.storage import get_storage

log = logging.getLogger(__name__)

PLATFORM = "instagram"
FORMATS = ("story", "reel")
POST_READY = (PS.DRAFT, PS.SCHEDULED, PS.PUBLISHING, PS.PUBLISHED)
POST_PLANNED = (PS.SCHEDULED, PS.PUBLISHING, PS.PUBLISHED)
HTTPS_WARNING = ("S3 benötigt: Instagram Reels/Stories brauchen öffentliche https-Medien-URLs "
                 "(STORAGE_BACKEND=s3 + S3_PUBLIC_BASE_URL) – nichts eingeplant")


def _env_int(name: str, default: int) -> int:
    try:
        return int(os.environ.get(name, default))
    except ValueError:
        return default


def _env_bool(name: str, default: bool = False) -> bool:
    v = os.environ.get(name)
    if v is None:
        return default
    return v.strip().lower() in ("1", "true", "yes", "ja", "on")


def _config() -> dict:
    return {
        "min_score": _env_int("INSTAGRAM_FORMATS_MIN_SCORE", 80),
        "stories_per_day": _env_int("INSTAGRAM_STORIES_PER_DAY", 3),
        "stories_separate": _env_bool("INSTAGRAM_STORIES_SEPARATE_QUOTA", False),
        "reel_enabled": _env_bool("INSTAGRAM_REELS_ENABLED", True),
        "story_enabled": _env_bool("INSTAGRAM_STORIES_ENABLED", True),
    }


def story_caption(ci: cap.CaptionInput) -> str:
    """Wird bei Stories nicht angezeigt, dient aber der Compliance-Dokumentation."""
    lines = ["Anzeige | Affiliate-Link (Instagram-Story)", "", f"{ci.label}: {ci.title[:80]}",
             f"Preis: {fmt_eur(ci.price_cents)}"]
    if ci.coupon_code:
        lines.append(f"Gutscheincode: {ci.coupon_code}")
    lines += [f"Preis Stand: {ci.price_stand}. Preise können sich jederzeit ändern.", "Link in Bio",
              "Als Amazon-Partner verdiene ich an qualifizierten Verkäufen (Partnerlink)."]
    return "\n".join(lines)


def reel_caption(ci: cap.CaptionInput, rng: random.Random) -> tuple[str, str]:
    text, var = cap.instagram(ci, rng=rng)
    old = "🔗 Link in der Bio / Story"
    new = "🔗 Link in Bio"
    if old in text:
        return text.replace(old, new), var
    marker = "\n\nAls Amazon-Partner"
    return text.replace(marker, f"\n\n{new}{marker}", 1), var


def _has_passed_check(db: Session, pub_id: int) -> bool:
    return bool(db.scalar(select(ComplianceCheck.id).where(ComplianceCheck.publication_id == pub_id,
                                                           ComplianceCheck.passed.is_(True)).limit(1)))


def _story_count_24h(db: Session, t, horizon) -> int:
    planned = db.scalar(select(func.count()).select_from(Publication).where(
        Publication.platform == PLATFORM, Publication.format == "story", Publication.status == PS.SCHEDULED,
        Publication.scheduled_at <= horizon)) or 0
    published = db.scalar(select(func.count()).select_from(Publication).where(
        Publication.platform == PLATFORM, Publication.format == "story",
        Publication.status.in_([PS.PUBLISHED, PS.PUBLISHING]),
        Publication.published_at >= t - timedelta(hours=24))) or 0
    return planned + published


class InstagramFormatsAgent(Agent):
    name, title = "instagram_formats", "Instagram Reels & Story Agent"
    description = "Ergänzt starke Deals mit eingeplantem Instagram-Post um eine Story und ein Reel."

    def __init__(self, seed: int | None = None):
        self.rng = random.Random(seed)

    # ------------------------------------------------------------------ Hauptlauf
    def run(self, db: Session, ctx: AgentContext) -> dict:
        s = get_settings()
        cfg = _config()
        t = ctx.clock()
        stats = {"deals": 0, "created": 0, "scheduled": 0, "manual": 0, "failed": 0, "capacity_full": 0,
                 "skipped_score": 0, "waiting_for_post": 0, "skipped_no_https": 0, "reel_skipped_no_ffmpeg": 0,
                 "reel_errors": 0}
        st = db.get(PlatformState, PLATFORM)
        if st is None or not st.enabled or st.kill_switch:
            return {**stats, "skipped": "Instagram deaktiviert"}
        self._warned = False
        min_score = max(cfg["min_score"], st.min_score)
        deals = db.scalars(select(Deal).where(Deal.status.in_([S.APPROVED, S.SCHEDULED, S.PUBLISHED]))
                           .order_by(Deal.priority.desc())).all()
        for d in deals:
            if d.score < min_score:
                stats["skipped_score"] += 1
                continue
            post = self._approved_post(db, d)
            if post is None:
                continue
            if post.status not in POST_PLANNED:
                stats["waiting_for_post"] += 1  # erst der Scheduler, sonst bricht er Story/Reel als Duplikat ab
                continue
            if not self._https_ok(db, post.media.public_url if post.media else None, s.dry_run):
                stats["skipped_no_https"] += 1
                continue
            stats["deals"] += 1
            if d.status in (S.APPROVED, S.SCHEDULED):
                self._create_drafts(db, d, post, cfg, t, stats)
            planned = False
            for p in self._open_drafts(db, d):
                planned |= self._schedule(db, p, d, st, cfg, t, s.dry_run, stats)
            if planned and d.status == S.APPROVED:
                transition(db, d, S.SCHEDULED, self.name, "Story/Reel eingeplant")
        return stats

    # ------------------------------------------------------------------ Hilfen
    @staticmethod
    def _approved_post(db: Session, d: Deal) -> Publication | None:
        for p in d.publications:
            if (p.platform.value == PLATFORM and p.format == "post" and p.status in POST_READY
                    and p.price_cents_at_creation == d.current_price_cents and _has_passed_check(db, p.id)):
                return p
        return None

    def _https_ok(self, db: Session, url: str | None, dry_run: bool) -> bool:
        if dry_run or (url or "").startswith("https://"):
            return True
        if not self._warned:
            log_error(db, f"agent:{self.name}", HTTPS_WARNING, level="warning", context={"media_url": url})
            self._warned = True
        return False

    @staticmethod
    def _open_drafts(db: Session, d: Deal) -> list[Publication]:
        return [p for p in d.publications if p.platform.value == PLATFORM and p.format in FORMATS
                and p.status == PS.DRAFT and p.price_cents_at_creation == d.current_price_cents
                and p.id is not None and _has_passed_check(db, p.id)]

    def _create_drafts(self, db: Session, d: Deal, post: Publication, cfg: dict, t, stats: dict) -> None:
        s = get_settings()
        tpl = post.template or "bold_center"
        stand = fmt_local(aware(d.price_checked_at) or t)
        label = deal_label(d)
        ref_ok = d.reference_kind == "median_90d"
        cd = CreativeData(title=d.product.title, price_cents=d.current_price_cents,
                          reference_price_cents=d.reference_price_cents if ref_ok else None,
                          discount_pct=d.discount_pct if ref_ok else None, label=label, category=d.product.category,
                          price_stand=stand, brand=d.product.brand, coupon_code=d.coupon_code)
        ci = cap.CaptionInput(title=d.product.title, price_cents=d.current_price_cents,
                              reference_price_cents=cd.reference_price_cents, discount_pct=cd.discount_pct,
                              label=label, category=d.product.category, price_stand=stand,
                              coupon_code=d.coupon_code, editorial_note=d.editorial_note)
        page = f"{s.public_base_url.rstrip('/')}/deals/{d.slug}"
        for fmt in FORMATS:
            if not cfg[f"{fmt}_enabled"]:
                continue
            h = content_hash(PLATFORM, d.id, d.current_price_cents, fmt)
            if db.scalar(select(Publication.id).where(Publication.platform == PLATFORM,
                                                      Publication.content_hash == h)):
                continue
            if fmt == "story":
                asset = self._story_asset(db, d, cd, tpl)
                text, var = story_caption(ci), None
            else:
                if not shutil.which("ffmpeg"):
                    stats["reel_skipped_no_ffmpeg"] += 1
                    continue
                try:
                    asset = self._reel_asset(db, d, cd, tpl)
                except Exception as e:  # Render-Fehler dürfen den Lauf nicht stoppen
                    stats["reel_errors"] += 1
                    log_error(db, f"agent:{self.name}", f"Reel-Rendering fehlgeschlagen (Deal {d.id}): {e}",
                              level="warning", exc=e)
                    continue
                text, var = reel_caption(ci, self.rng)
            p = Publication(deal_id=d.id, platform=Platform.INSTAGRAM, format=fmt, status=PS.DRAFT, caption=text,
                            link_url=f"{page}?src=instagram_{fmt}", media_id=asset.id, template=asset.template,
                            caption_variant=var, price_cents_at_creation=d.current_price_cents, content_hash=h)
            d.publications.append(p)
            db.flush()
            stats["created"] += 1
            res = run_compliance(db, p, t)
            if not res.passed:
                p.status = PS.FAILED
                p.last_error = "; ".join(i.message for i in res.issues if i.severity == "error")
                stats["failed"] += 1
            db.flush()

    @staticmethod
    def _story_asset(db: Session, d: Deal, cd: CreativeData, tpl: str) -> MediaAsset:
        existing = [m for m in d.media if m.kind == "story" and m.price_cents_rendered == d.current_price_cents]
        if existing:
            return max(existing, key=lambda m: m.id)
        key = f"deals/{d.id}/story-{tpl}-{d.current_price_cents}.png"
        url = get_storage().put(key, render_png(cd, "story", tpl), "image/png")
        w, h = SIZES["story"]
        a = MediaAsset(deal_id=d.id, kind="story", template=tpl, storage_key=key, public_url=url, width=w,
                       height=h, license="generated", price_cents_rendered=d.current_price_cents)
        d.media.append(a)
        db.flush()
        return a

    @staticmethod
    def _reel_asset(db: Session, d: Deal, cd: CreativeData, tpl: str) -> MediaAsset:
        mp4 = render_reel_mp4(cd, tpl)
        key = f"deals/{d.id}/reel-{tpl}-{d.current_price_cents}.mp4"
        url = get_storage().put(key, mp4, "video/mp4")
        w, h = SIZES["reel"]
        a = MediaAsset(deal_id=d.id, kind="reel", template=tpl, storage_key=key, public_url=url, width=w,
                       height=h, license="generated", price_cents_rendered=d.current_price_cents)
        d.media.append(a)
        db.flush()
        return a

    def _schedule(self, db: Session, p: Publication, d: Deal, st: PlatformState, cfg: dict, t, dry_run: bool,
                  stats: dict) -> bool:
        if not self._https_ok(db, p.media.public_url if p.media else None, dry_run):
            stats["skipped_no_https"] += 1
            return False
        if st.requires_manual_approval:
            p.status, p.scheduled_at = PS.PENDING_APPROVAL, t
            stats["manual"] += 1
            return True
        horizon = t + timedelta(hours=24)
        taken = [aware(x) for x in db.scalars(select(Publication.scheduled_at).where(
            Publication.platform == PLATFORM, Publication.status == PS.SCHEDULED)).all() if x]
        if p.format == "story" and _story_count_24h(db, t, horizon) >= cfg["stories_per_day"]:
            stats["capacity_full"] += 1
            return False
        if not (p.format == "story" and cfg["stories_separate"]):
            planned_24h = len([x for x in taken if x <= horizon]) + freq.published_last_24h(db, PLATFORM, t)
            if planned_24h >= st.daily_limit:
                stats["capacity_full"] += 1
                return False  # bleibt Entwurf, nächster Lauf versucht es erneut
        p.scheduled_at = freq.next_slot(db, PLATFORM, t, taken)
        p.status = PS.SCHEDULED
        p.last_error = None
        db.flush()
        stats["scheduled"] += 1
        return True
