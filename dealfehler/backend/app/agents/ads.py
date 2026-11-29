"""Pinterest-Werbe-Agent: bewirbt die erfolgreichsten organischen Pins über die Pinterest Ads API v5.

Sicherheitsprinzipien (alle hart, nicht abschaltbar):

* Ohne Tages- UND Monatsbudget (> 0 €) wird nichts angelegt; bestehende Anzeigen werden dann pausiert.
* Neue Kampagnen/Anzeigengruppen/Anzeigen entstehen im Status PAUSED, außer ``PINTEREST_ADS_AUTO_ACTIVATE=true``.
* Summe der Tageslimits aller laufenden Kampagnen + heutige Ausgaben ≤ Tagesbudget;
  Monatsausgaben + Tageslimits ≤ Monatsbudget – sonst wird pausiert bzw. nichts Neues angelegt.
* Deal mit Preisänderung/abgelaufen/fehlerhaft bzw. pausierter Beitrag → Anzeige sofort pausiert.
* Jede gemessene Ausgabe wird als ``CostEntry(provider="pinterest_ads")`` gespeichert.
* ``DRY_RUN`` → keine HTTP-Aufrufe, nur Simulation.
* Beworben wird der bestehende Pin; dessen Beschreibung beginnt mit „Anzeige“ (sonst kein Kandidat).

Zuordnung Beitrag → Kampagne/Anzeige liegt ohne Schemaänderung in ``publication.metrics["ads"]``.
"""
from __future__ import annotations

import os
from collections.abc import Callable
from dataclasses import dataclass
from datetime import datetime, timedelta

from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.agents.base import Agent, AgentContext
from app.config import get_settings
from app.domain.settings_store import get_value
from app.domain.timeutil import aware
from app.models import Click, CostEntry, Deal, Platform, PlatformState, Publication
from app.models import DealStatus as DS
from app.models import PublicationStatus as PS
from app.ops import log_error, send_alert
from app.publishers.pinterest_ads import (
    ACTIVE,
    PAUSED,
    PinterestAdsClient,
    PinterestAdsError,
    eur_to_micro,
    micro_to_eur,
)

PROVIDER = "pinterest_ads"
CANDIDATE_DAYS = 14
MIN_SCORE = 75
ACTIVE_DEAL_STATES = (DS.PUBLISHED, DS.SCHEDULED)
STOP_DEAL_STATES = (DS.PRICE_CHANGED, DS.EXPIRED, DS.FAILED, DS.REJECTED)
LIVE_STATES = ("active", "paused")  # bei Pinterest vorhanden und (manuell) aktivierbar → zählt zum Budget
AD_MARKERS = ("anzeige", "werbung")


def _env_float(name: str, default: float) -> float:
    try:
        return max(0.0, float(os.environ.get(name, "") or default))
    except ValueError:
        return 0.0  # unlesbare Budgetangabe → sicherheitshalber 0


def _env_int(name: str, default: int) -> int:
    try:
        return max(0, int(os.environ.get(name, "") or default))
    except ValueError:
        return default


@dataclass
class AdsConfig:
    ad_account_id: str
    daily_budget_eur: float
    monthly_budget_eur: float
    auto_activate: bool
    per_ad_daily_eur: float
    max_cpc_eur: float
    min_clicks: int
    max_new_per_run: int
    max_runtime_days: int
    eur_usd_rate: float

    @classmethod
    def from_env(cls) -> AdsConfig:
        daily = _env_float("PINTEREST_ADS_DAILY_BUDGET_EUR", 0)
        return cls(
            ad_account_id=os.environ.get("PINTEREST_AD_ACCOUNT_ID", "").strip(),
            daily_budget_eur=daily,
            monthly_budget_eur=_env_float("PINTEREST_ADS_MONTHLY_BUDGET_EUR", 0),
            auto_activate=os.environ.get("PINTEREST_ADS_AUTO_ACTIVATE", "false").strip().lower() in ("1", "true", "yes"),
            per_ad_daily_eur=min(_env_float("PINTEREST_ADS_PER_AD_DAILY_EUR", daily) or daily, daily),
            max_cpc_eur=_env_float("PINTEREST_ADS_MAX_CPC_EUR", 0.30),
            min_clicks=_env_int("PINTEREST_ADS_MIN_CLICKS", 1),
            max_new_per_run=_env_int("PINTEREST_ADS_MAX_NEW_PER_RUN", 1),
            max_runtime_days=_env_int("PINTEREST_ADS_MAX_RUNTIME_DAYS", 7),
            eur_usd_rate=_env_float("PINTEREST_ADS_EUR_USD_RATE", 1.08),
        )

    @property
    def enabled(self) -> bool:
        return self.daily_budget_eur > 0 and self.monthly_budget_eur > 0 and self.per_ad_daily_eur > 0


def _ads(p: Publication) -> dict | None:
    a = (p.metrics or {}).get("ads")
    return a if isinstance(a, dict) else None


def _set_ads(p: Publication, data: dict) -> None:
    p.metrics = {**(p.metrics or {}), "ads": data}  # neues Objekt → SQLAlchemy erkennt die JSON-Änderung


def spent_eur(db: Session, *, day: str | None = None, month: str | None = None) -> float:
    """Gemessene Werbeausgaben (EUR) für einen UTC-Tag (YYYY-MM-DD) oder Monat (YYYY-MM)."""
    rows = db.scalars(select(CostEntry.units).where(CostEntry.provider == PROVIDER)).all()
    total = 0.0
    for u in rows:
        d = str((u or {}).get("date", ""))
        if (day and d == day) or (month and d.startswith(month)):
            total += float((u or {}).get("eur") or 0)
    return round(total, 6)


class PinterestAdsAgent(Agent):
    name, title = "pinterest_ads", "Pinterest Ads Agent"
    description = ("Bewirbt die klickstärksten veröffentlichten Pins (Score ≥ 75) mit hartem Tages-/Monatsbudget; "
                   "neue Anzeigen standardmäßig pausiert, Preisänderung pausiert sofort.")

    def __init__(self, client: PinterestAdsClient | None = None,
                 client_factory: Callable[[AdsConfig], PinterestAdsClient] | None = None,
                 config: AdsConfig | None = None):
        self._client = client
        self._client_factory = client_factory
        self._config = config

    # ---------- Hilfen ----------
    def _client_for(self, cfg: AdsConfig) -> PinterestAdsClient:
        if self._client is None:
            self._client = (self._client_factory(cfg) if self._client_factory
                            else PinterestAdsClient(ad_account_id=cfg.ad_account_id))
        return self._client

    @staticmethod
    def _managed(db: Session, t: datetime) -> list[Publication]:
        since = t - timedelta(days=120)
        pubs = db.scalars(select(Publication).where(
            Publication.platform == Platform.PINTEREST, Publication.published_at.is_not(None),
            Publication.published_at >= since)).all()
        return [p for p in pubs if _ads(p)]

    def _pause(self, p: Publication, reason: str, t: datetime, client: PinterestAdsClient | None,
               dry: bool) -> None:
        a = dict(_ads(p) or {})
        if not dry and not a.get("dry_run") and client is not None:
            # Anzeige zuerst (wirkt sofort), danach Kampagne als zweite Sicherung
            if a.get("ad_id"):
                client.set_ad_status(a["ad_id"], PAUSED)
            if a.get("campaign_id"):
                client.set_campaign_status(a["campaign_id"], PAUSED)
        a.update(state="stopped", status=PAUSED, stop_reason=reason, stopped_at=t.isoformat())
        _set_ads(p, a)

    @staticmethod
    def _stop_reason(p: Publication, t: datetime, cfg: AdsConfig) -> str | None:
        d = p.deal
        if d is None:
            return "Deal fehlt"
        if d.status in STOP_DEAL_STATES:
            return f"Deal-Status {d.status.value}"
        if d.status not in ACTIVE_DEAL_STATES:
            return f"Deal nicht aktiv ({d.status.value})"
        if p.status != PS.PUBLISHED:
            return f"Beitrag {p.status.value}"
        if d.valid_until and aware(d.valid_until) <= t:
            return "Angebot abgelaufen"
        a = _ads(p) or {}
        if a.get("price_cents") is not None and a["price_cents"] != d.current_price_cents:
            return "Preis geändert"
        created = a.get("created_at")
        if created and cfg.max_runtime_days and datetime.fromisoformat(created) + timedelta(days=cfg.max_runtime_days) <= t:
            return f"Maximale Laufzeit {cfg.max_runtime_days} Tage erreicht"
        return None

    def _sync_spend(self, db: Session, live: list[Publication], client: PinterestAdsClient, t: datetime,
                    cfg: AdsConfig) -> int:
        """Holt Ausgaben je Anzeige und Tag und bucht nur die Differenz als CostEntry (idempotent)."""
        by_ad = {a["ad_id"]: p for p in live if (a := _ads(p)) and a.get("ad_id") and not a.get("dry_run")}
        if not by_ad:
            return 0
        oldest = min(datetime.fromisoformat(_ads(p)["created_at"]) for p in by_ad.values())
        start = max(oldest, t - timedelta(days=89)).date().isoformat()
        rows = client.ad_analytics(list(by_ad), start, t.date().isoformat(), granularity="DAY")
        booked = 0
        for m in rows:
            p = by_ad.get(m.ad_id)
            if p is None:
                continue
            a = dict(_ads(p))
            days = dict(a.get("spend_micro_by_date") or {})
            delta = m.spend_micro - int(days.get(m.date, 0))
            if delta:
                eur = micro_to_eur(delta)
                db.add(CostEntry(provider=PROVIDER, operation="ad_spend", cost_usd=round(eur * cfg.eur_usd_rate, 6),
                                 units={"date": m.date, "ad_id": m.ad_id, "campaign_id": a.get("campaign_id"),
                                        "publication_id": p.id, "spend_micro": delta, "eur": eur, "currency": "EUR",
                                        "clicks": m.clicks, "impressions": m.impressions}))
                booked += 1
            days[m.date] = m.spend_micro
            stats = dict(a.get("daily") or {})
            stats[m.date] = {"clicks": m.clicks, "impressions": m.impressions}
            a.update(spend_micro_by_date=days, daily=stats,
                     spend_eur=round(sum(micro_to_eur(v) for v in days.values()), 2),
                     clicks=sum(v["clicks"] for v in stats.values()),
                     impressions=sum(v["impressions"] for v in stats.values()), synced_at=t.isoformat())
            _set_ads(p, a)
        db.flush()
        return booked

    @staticmethod
    def candidates(db: Session, t: datetime, cfg: AdsConfig, *, dry: bool = False) -> list[tuple[Publication, int]]:
        since = t - timedelta(days=CANDIDATE_DAYS)
        clicks = func.count(Click.id)
        rows = db.execute(
            select(Publication, clicks)
            .join(Deal, Deal.id == Publication.deal_id)
            .outerjoin(Click, Click.publication_id == Publication.id)
            .where(Publication.platform == Platform.PINTEREST, Publication.status == PS.PUBLISHED,
                   Publication.published_at >= since, Publication.external_id.is_not(None),
                   Deal.status.in_(ACTIVE_DEAL_STATES), Deal.score >= MIN_SCORE)
            .group_by(Publication.id, Deal.score)
            .order_by(clicks.desc(), Deal.score.desc(), Publication.published_at.desc())
        ).all()
        out = []
        for p, n in rows:
            a = _ads(p)
            if a and (dry or not a.get("dry_run")):
                continue  # schon beworben/simuliert (oder beendet) – keine zweite Kampagne
            if n < cfg.min_clicks:
                continue
            if not (p.caption or "").strip().lower().startswith(AD_MARKERS):
                continue  # Werbekennzeichnung muss im Pin selbst stehen
            if p.deal.valid_until and aware(p.deal.valid_until) <= t:
                continue
            out.append((p, int(n)))
        return out

    # ---------- Lauf ----------
    def run(self, db: Session, ctx: AgentContext) -> dict:
        t = ctx.clock()
        cfg = self._config or AdsConfig.from_env()
        dry = get_settings().dry_run
        stats = {"dry_run": dry, "paused": 0, "created": 0, "spend_entries": 0, "skipped": None}
        managed = self._managed(db, t)
        live = [p for p in managed if (_ads(p) or {}).get("state") in LIVE_STATES]
        if not dry:
            live = [p for p in live if not _ads(p).get("dry_run")]

        st = db.get(PlatformState, "pinterest")
        halt = None
        if get_value(db, "global_kill_switch", False):
            halt = "Globaler Not-Aus"
        elif st is not None and st.kill_switch:
            halt = "Not-Aus Pinterest"
        elif not cfg.enabled:
            halt = "Kein Werbebudget (PINTEREST_ADS_DAILY_BUDGET_EUR/PINTEREST_ADS_MONTHLY_BUDGET_EUR = 0)"

        if not live and halt:
            stats["skipped"] = halt
            return stats  # nichts zu tun, kein einziger API-Aufruf

        client = None
        if not dry:
            client = self._client_for(cfg)
            if not client.is_configured():
                stats["skipped"] = "Pinterest Ads nicht konfiguriert (Token/PINTEREST_AD_ACCOUNT_ID)"
                if live:
                    send_alert("Pinterest Ads: laufende Anzeigen, aber Zugang fehlt – bitte im Werbekonto prüfen!")
                return stats

        # 1) Sicherheit zuerst: Deals mit Preisänderung/Ablauf → sofort pausieren
        for p in list(live):
            reason = halt or self._stop_reason(p, t, cfg)
            if reason:
                try:
                    self._pause(p, reason, t, client, dry)
                    stats["paused"] += 1
                    live.remove(p)
                except Exception as e:  # Fehler melden, die übrigen trotzdem pausieren
                    log_error(db, f"agent:{self.name}", f"Pausieren fehlgeschlagen (Beitrag {p.id}): {e}",
                              exc=e, alert=True)
        db.flush()
        if halt:
            stats["skipped"] = halt
            return stats

        # 2) Ausgaben synchronisieren (nur echte Anzeigen)
        if not dry and live:
            try:
                stats["spend_entries"] = self._sync_spend(db, live, client, t, cfg)
            except PinterestAdsError as e:
                # Ohne aktuelle Ausgaben keine neuen Anzeigen (Budget nicht prüfbar)
                log_error(db, f"agent:{self.name}", f"Ausgaben nicht abrufbar: {e}", exc=e, level="warning")
                stats["skipped"] = "Ausgaben nicht abrufbar – keine neuen Anzeigen"
                return stats

        # 3) Harte Budgetgrenzen
        today, month = t.date().isoformat(), t.strftime("%Y-%m")
        spent_day, spent_month = spent_eur(db, day=today), spent_eur(db, month=month)
        committed = sum(float(_ads(p).get("daily_cap_eur") or 0) for p in live)
        stats.update(spent_today_eur=round(spent_day, 2), spent_month_eur=round(spent_month, 2),
                     committed_daily_eur=round(committed, 2))
        over = None
        if spent_day >= cfg.daily_budget_eur:
            over = f"Tagesbudget erreicht ({spent_day:.2f} / {cfg.daily_budget_eur:.2f} €)"
        elif spent_month + committed > cfg.monthly_budget_eur:
            over = f"Monatsbudget erreicht ({spent_month:.2f} + {committed:.2f} / {cfg.monthly_budget_eur:.2f} €)"
        if over:
            for p in list(live):
                try:
                    self._pause(p, over, t, client, dry)
                    stats["paused"] += 1
                    live.remove(p)
                except Exception as e:  # Fehler melden, die übrigen trotzdem pausieren
                    log_error(db, f"agent:{self.name}", f"Pausieren fehlgeschlagen (Beitrag {p.id}): {e}",
                              exc=e, alert=True)
            if stats["paused"]:
                send_alert(f"Pinterest Ads pausiert: {over}")
            stats["skipped"] = over
            return stats

        # 4) Neue Anzeigen für die klickstärksten Pins
        cap = cfg.per_ad_daily_eur
        currency_ok = dry
        created_ids = []
        for p, n_clicks in self.candidates(db, t, cfg, dry=dry):
            if stats["created"] >= cfg.max_new_per_run:
                break
            if spent_day + committed + cap > cfg.daily_budget_eur + 1e-9:
                stats["skipped"] = "Tagesbudget ausgeschöpft"
                break
            if spent_month + committed + cap > cfg.monthly_budget_eur + 1e-9:
                stats["skipped"] = "Monatsbudget ausgeschöpft"
                break
            if not currency_ok:
                cur = client.currency()
                if cur != "EUR":
                    log_error(db, f"agent:{self.name}", f"Werbekonto-Währung {cur!r} ≠ EUR – keine Anzeigen angelegt",
                              alert=True)
                    stats["skipped"] = f"Währung {cur} statt EUR"
                    break
                currency_ok = True
            status = ACTIVE if cfg.auto_activate else PAUSED
            entry = {"state": "active" if cfg.auto_activate else "paused", "status": status,
                     "daily_cap_eur": cap, "max_cpc_eur": cfg.max_cpc_eur, "pin_id": p.external_id,
                     "price_cents": p.deal.current_price_cents, "organic_clicks": n_clicks,
                     "created_at": t.isoformat(), "targeting": {"LOCATION": ["DE"], "LOCALE": ["de"]}}
            if dry:
                _set_ads(p, {**entry, "dry_run": True, "state": "paused" if not cfg.auto_activate else "active"})
            else:
                name = f"DealFehler #{p.deal_id} Pin {p.external_id}"
                ids: dict = {}
                try:
                    ids["campaign_id"] = client.create_campaign(name, eur_to_micro(cap), status=status)
                    ids["ad_group_id"] = client.create_ad_group(ids["campaign_id"], name, eur_to_micro(cfg.max_cpc_eur),
                                                                status=status)
                    ids["ad_id"] = client.create_ad(ids["ad_group_id"], p.external_id, name, status=status)
                except PinterestAdsError as e:
                    if ids.get("campaign_id"):
                        try:  # halb angelegte Kampagne stilllegen
                            client.set_campaign_status(ids["campaign_id"], PAUSED)
                        except PinterestAdsError:
                            pass
                    _set_ads(p, {**entry, **ids, "state": "failed", "status": PAUSED, "error": str(e)[:500]})
                    log_error(db, f"agent:{self.name}", f"Anlage fehlgeschlagen (Beitrag {p.id}): {e}", exc=e)
                    if e.rate_limited:
                        break
                    continue
                _set_ads(p, {**entry, **ids})
            committed += cap
            stats["created"] += 1
            created_ids.append(p.id)
        stats["created_publications"] = created_ids
        stats["committed_daily_eur"] = round(committed, 2)
        return stats
