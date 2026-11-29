"""Link-in-Bio (öffentlich) und WhatsApp-Versandhilfen (Dashboard).

WhatsApp-Kanäle haben keine offizielle Veröffentlichungs-API für Dritte. Deshalb gibt es hier bewusst keinen Bot
und keine WhatsApp-Web-Automatisierung – nur vorbereitete Inhalte, die ein Mensch per Teilen-Dialog postet.
"""
from __future__ import annotations

import mimetypes

from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import Response
from sqlalchemy.orm import Session

from app.api.deps import viewer
from app.api.public import VISIBLE, _card, _visible_stmt
from app.config import get_settings
from app.db import get_db
from app.domain.compliance import AMAZON_DISCLOSURE
from app.domain.timeutil import fmt_eur, fmt_local, now
from app.models import Deal, Publication, User
from app.storage import get_storage

public_router = APIRouter(prefix="/api/public/links")
router = APIRouter(prefix="/api/whatsapp")

DIGEST_LIMIT = 5


def telegram_channel_url(channel_id: str | None) -> str | None:
    """Nur öffentliche Kanäle (@name) haben einen teilbaren Link; numerische IDs nicht."""
    if not channel_id:
        return None
    cid = channel_id.strip()
    if cid.startswith("https://t.me/"):
        return cid
    if cid.startswith("@") and len(cid) > 1:
        return f"https://t.me/{cid[1:]}"
    return None


@public_router.get("")
def channel_links():
    """Öffentliche Kanal-Links für die Link-in-Bio-Seite. Enthält ausschließlich öffentliche URLs, keine Geheimnisse."""
    s = get_settings()
    return {
        "whatsapp_channel_url": s.whatsapp_channel_invite_url or None,
        "telegram_channel_url": telegram_channel_url(s.telegram_channel_id),
        "site_url": s.public_base_url.rstrip("/"),
        "disclosure": AMAZON_DISCLOSURE,
    }


def _deal_url(slug: str, src: str = "whatsapp") -> str:
    return f"{get_settings().public_base_url.rstrip('/')}/deals/{slug}?src={src}"


def build_digest(db: Session, limit: int = DIGEST_LIMIT) -> dict:
    rows = db.scalars(_visible_stmt().where(Deal.status.in_(VISIBLE))
                      .order_by(Deal.score.desc(), Deal.created_at.desc()).limit(limit)).all()
    items = []
    for d in rows:
        c = _card(d)
        items.append({**c, "url": _deal_url(d.slug)})
    lines = ["Anzeige | Affiliate-Links", "", f"💚 *DealFehler – Top {len(items)} Deals des Tages*", ""]
    if not items:
        lines.append("Aktuell keine aktiven Deals.")
    for i, it in enumerate(items, 1):
        lines.append(f"{i}. {it['label']}: {it['title'][:90]}")
        price = f"   💶 {fmt_eur(it['price_cents'])}"
        if it["reference_price_cents"] and it["discount_pct"]:
            price += f" (Ø 90 Tage {fmt_eur(it['reference_price_cents'])}, -{int(it['discount_pct'])} %)"
        lines.append(price)
        lines.append(f"   🕒 Preis Stand: {it['price_stand'] or 'unbekannt'}")
        lines.append(f"   👉 {it['url']}")
        lines.append("")
    lines += ["Preise können sich jederzeit ändern; maßgeblich ist der Preis beim Händler.",
              f"{AMAZON_DISCLOSURE} Für dich ohne Mehrkosten."]
    return {"text": "\n".join(lines), "count": len(items), "generated_at": fmt_local(now()),
            "items": [{"slug": it["slug"], "title": it["title"], "price_cents": it["price_cents"],
                       "price_stand": it["price_stand"], "url": it["url"], "image_url": it["image_url"]}
                      for it in items]}


@router.get("/digest")
def whatsapp_digest(db: Session = Depends(get_db), _: User = Depends(viewer)):
    """Tages-Zusammenfassung der Top-5 aktiven Deals zum manuellen Teilen im WhatsApp-Kanal."""
    return build_digest(db)


@router.get("/publications/{pid}/image")
def publication_image(pid: int, db: Session = Depends(get_db), _: User = Depends(viewer)):
    """Bild eines Beitrags über die API ausliefern (CORS-fähig), damit der Browser es als Datei teilen kann."""
    p = db.get(Publication, pid)
    if not p or not p.media:
        raise HTTPException(404, "Kein Bild vorhanden")
    try:
        data = get_storage().get(p.media.storage_key)
    except Exception:
        raise HTTPException(404, "Bild nicht gefunden") from None
    ctype = mimetypes.guess_type(p.media.storage_key)[0] or "image/png"
    return Response(data, media_type=ctype, headers={"Cache-Control": "private, max-age=300"})

