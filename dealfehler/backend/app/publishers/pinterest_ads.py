"""Pinterest Ads über die offizielle API v5 (Werbekonto, Kampagnen, Anzeigengruppen, Anzeigen).

Quelle: offizielle OpenAPI-Beschreibung, aus der die Referenz unter
https://developers.pinterest.com/docs/api/v5/ erzeugt wird
(https://github.com/pinterest/api-description, v5/openapi.json, Version 5.32.0).

Verwendete Endpunkte (alle mit OAuth-Scope ``ads:read`` bzw. ``ads:write``):

* ``GET   /v5/ad_accounts/{ad_account_id}``               – Werbekonto (u.a. ``currency``)
* ``POST  /v5/ad_accounts/{ad_account_id}/campaigns``     – Batch-Anlage (Liste, max. 30)
* ``PATCH /v5/ad_accounts/{ad_account_id}/campaigns``     – Batch-Update (``[{id, status}]``)
* ``POST  /v5/ad_accounts/{ad_account_id}/ad_groups``     – Batch-Anlage
* ``PATCH /v5/ad_accounts/{ad_account_id}/ad_groups``     – Batch-Update
* ``POST  /v5/ad_accounts/{ad_account_id}/ads``           – Batch-Anlage (``ad_group_id``, ``pin_id``, ``creative_type``)
* ``PATCH /v5/ad_accounts/{ad_account_id}/ads``           – Batch-Update
* ``GET   /v5/ad_accounts/{ad_account_id}/ads/analytics`` – ``start_date``, ``end_date`` (YYYY-MM-DD, UTC,
  max. 90 Tage zurück), ``ad_ids`` (max. 250), ``columns`` (kommagetrennt), ``granularity`` (TOTAL|DAY|HOUR|WEEK|MONTH)

Fakten aus der Spezifikation:

* Status (``EntityStatus``): ACTIVE, PAUSED, ARCHIVED, DRAFT, DELETED_DRAFT – Standard bei Anlage ist **ACTIVE**,
  deshalb wird der Status hier immer explizit gesetzt.
* Beträge (``daily_spend_cap``, ``lifetime_spend_cap``, ``bid_in_micro_currency``, ``budget_in_micro_currency``,
  Analytics-Spalten ``*_MICRO_DOLLAR``) sind Mikro-Einheiten der **Währung des Werbekontos** (1 € = 1.000.000).
* Objective ``CONSIDERATION`` (= Traffic/Klicks) ist eine Kampagne mit Campaign Budget Optimization (CBO):
  Budget auf Kampagnenebene (``daily_spend_cap``), Anzeigengruppen nur ``budget_type=CBO_ADGROUP``.
* Für ``CONSIDERATION``/``CLICKTHROUGH`` ist ``bid_in_micro_currency`` laut Spezifikation PFLICHT.
* Targeting: ``targeting_spec.LOCATION`` = ISO-Alpha-2-Ländercodes, ``LOCALE`` = ISO-639-1-Sprachcodes.
* ``intended_promotion_type=STANDARD_AD`` = Anzeigen aus bestehenden Pins.
* Batch-Antworten: ``{"items": [{"data": {...}, "exceptions": [...]}]}`` – Fehler je Element, HTTP 200 möglich.
"""
from __future__ import annotations

from collections.abc import Iterable
from dataclasses import dataclass

import httpx

from app.config import get_settings

ACTIVE, PAUSED = "ACTIVE", "PAUSED"
OBJECTIVE = "CONSIDERATION"  # Traffic auf die Ziel-URL des Pins (CBO-Objective)
BILLABLE_EVENT = "CLICKTHROUGH"  # Abrechnung pro Klick (CPC)
ANALYTICS_COLUMNS = ("AD_ID", "SPEND_IN_MICRO_DOLLAR", "PAID_IMPRESSION", "TOTAL_CLICKTHROUGH")
MICRO = 1_000_000


def eur_to_micro(eur: float) -> int:
    return int(round(eur * MICRO))


def micro_to_eur(micro: int | float) -> float:
    return round(float(micro) / MICRO, 6)


class PinterestAdsError(Exception):
    def __init__(self, message: str, *, status: int | None = None, rate_limited: bool = False,
                 retry_after_s: int | None = None):
        super().__init__(message)
        self.status = status
        self.rate_limited = rate_limited
        self.retry_after_s = retry_after_s


@dataclass
class AdMetrics:
    ad_id: str
    date: str
    spend_micro: int = 0
    impressions: int = 0
    clicks: int = 0


class PinterestAdsClient:
    """Dünner, injizierbarer Client. Jeder Aufruf geht an die echte API – DRY_RUN entscheidet der Agent."""

    def __init__(self, token: str | None = None, ad_account_id: str | None = None,
                 client: httpx.Client | None = None, base_url: str | None = None):
        s = get_settings()
        self.token = s.pinterest_access_token if token is None else token
        self.ad_account_id = (ad_account_id or "").strip()
        self.client = client or httpx.Client(base_url=base_url or s.pinterest_api_base, timeout=60)

    def is_configured(self) -> bool:
        return bool(self.token and self.ad_account_id)

    @property
    def _h(self) -> dict:
        return {"Authorization": f"Bearer {self.token}"}

    @property
    def _base(self) -> str:
        return f"/ad_accounts/{self.ad_account_id}"

    # ---------- HTTP ----------
    def _check(self, r: httpx.Response):
        if r.status_code == 429:
            ra = r.headers.get("retry-after")
            raise PinterestAdsError("Pinterest Ads Rate-Limit", status=429, rate_limited=True,
                                    retry_after_s=int(ra) if ra and ra.isdigit() else 3600)
        if not r.is_success:
            raise PinterestAdsError(f"HTTP {r.status_code}: {r.text[:300]}", status=r.status_code)
        return r.json()

    def _batch_one(self, method: str, path: str, item: dict) -> dict:
        r = self.client.request(method, f"{self._base}{path}", headers=self._h, json=[item])
        body = self._check(r)
        items = body.get("items") or []
        if not items:
            raise PinterestAdsError(f"Leere Batch-Antwort von {path}")
        first = items[0] or {}
        exc = first.get("exceptions")
        if exc:  # Spezifikation: Liste (Kampagnen/Anzeigengruppen) bzw. Objekt {code, message} (Anzeigen)
            raise PinterestAdsError(f"{path}: {exc}"[:500])
        data = first.get("data") or {}
        if not data.get("id"):
            raise PinterestAdsError(f"{path}: keine ID in der Antwort")
        return data

    # ---------- Werbekonto ----------
    def get_ad_account(self) -> dict:
        return self._check(self.client.get(self._base, headers=self._h))

    def currency(self) -> str | None:
        return self.get_ad_account().get("currency")

    # ---------- Anlage ----------
    def create_campaign(self, name: str, daily_spend_cap_micro: int, *, status: str = PAUSED,
                        end_time: int | None = None) -> str:
        item = {
            "name": name[:255], "status": status, "objective_type": OBJECTIVE,
            "intended_promotion_type": "STANDARD_AD",
            "is_campaign_budget_optimization": True,
            "daily_spend_cap": int(daily_spend_cap_micro),
            "is_performance_plus": False, "is_automated_campaign": False, "is_flexible_daily_budgets": False,
        }
        if end_time:
            item["end_time"] = int(end_time)
        return str(self._batch_one("POST", "/campaigns", item)["id"])

    def create_ad_group(self, campaign_id: str, name: str, bid_micro: int, *, status: str = PAUSED,
                        countries: Iterable[str] = ("DE",), locales: Iterable[str] = ("de",)) -> str:
        item = {
            "name": name[:255], "campaign_id": str(campaign_id), "status": status,
            "billable_event": BILLABLE_EVENT, "budget_type": "CBO_ADGROUP",
            "bid_strategy_type": "MAX_BID", "bid_in_micro_currency": int(bid_micro),
            "auto_targeting_enabled": False,  # keine automatische Ausweitung der Zielgruppe
            "targeting_spec": {"LOCATION": list(countries), "LOCALE": list(locales)},
        }
        return str(self._batch_one("POST", "/ad_groups", item)["id"])

    def create_ad(self, ad_group_id: str, pin_id: str, name: str, *, status: str = PAUSED,
                  destination_url: str | None = None) -> str:
        item = {"ad_group_id": str(ad_group_id), "pin_id": str(pin_id), "creative_type": "REGULAR",
                "name": name[:255], "status": status}
        if destination_url:
            item["destination_url"] = destination_url
        return str(self._batch_one("POST", "/ads", item)["id"])

    # ---------- Status ----------
    def set_campaign_status(self, campaign_id: str, status: str) -> None:
        self._batch_one("PATCH", "/campaigns", {"id": str(campaign_id), "status": status})

    def set_ad_group_status(self, ad_group_id: str, status: str) -> None:
        self._batch_one("PATCH", "/ad_groups", {"id": str(ad_group_id), "status": status})

    def set_ad_status(self, ad_id: str, status: str) -> None:
        self._batch_one("PATCH", "/ads", {"id": str(ad_id), "status": status})

    # ---------- Analytics ----------
    def ad_analytics(self, ad_ids: list[str], start_date: str, end_date: str,
                     granularity: str = "DAY") -> list[AdMetrics]:
        """Ausgaben (Mikro-Einheiten der Kontowährung), bezahlte Impressionen, Klicks je Anzeige und Tag."""
        out: list[AdMetrics] = []
        ids = [str(a) for a in ad_ids if a]
        for i in range(0, len(ids), 250):
            r = self.client.get(f"{self._base}/ads/analytics", headers=self._h, params={
                "start_date": start_date, "end_date": end_date, "ad_ids": ids[i:i + 250],
                "columns": ",".join(ANALYTICS_COLUMNS), "granularity": granularity})
            rows = self._check(r)
            for row in rows if isinstance(rows, list) else []:
                # Spalten ohne Wert können fehlen (Spezifikation) → 0
                out.append(AdMetrics(
                    ad_id=str(row.get("AD_ID")), date=str(row.get("DATE") or end_date),
                    spend_micro=int(row.get("SPEND_IN_MICRO_DOLLAR") or 0),
                    impressions=int(row.get("PAID_IMPRESSION") or 0),
                    clicks=int(row.get("TOTAL_CLICKTHROUGH") or 0)))
        return out

    def health(self) -> dict:
        if not self.is_configured():
            return {"configured": False}
        try:
            acc = self.get_ad_account()
            return {"configured": True, "ok": True, "detail": {"currency": acc.get("currency"), "name": acc.get("name")}}
        except (httpx.HTTPError, PinterestAdsError) as e:
            return {"configured": True, "ok": False, "detail": str(e)[:300]}
