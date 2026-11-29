"""Amazon Creators API (Nachfolger der Product Advertising API 5, OAuth 2.0).

Quellen (offizielle Doku, abgerufen 2026-11-29):
* Migration:    https://affiliate-program.amazon.com/creatorsapi/docs/en-us/migrating-to-creatorsapi-from-paapi
* cURL / Token: https://affiliate-program.amazon.com/creatorsapi/docs/en-us/get-started/using-curl
* Versionen:    https://affiliate-program.amazon.com/creatorsapi/docs/en-us/concepts/understanding-versions
* Header:       https://affiliate-program.amazon.com/creatorsapi/docs/en-us/concepts/common-request-headers-and-parameters
* Limits:       https://affiliate-program.amazon.com/creatorsapi/docs/en-us/concepts/api-rates
* GetItems:     https://affiliate-program.amazon.com/creatorsapi/docs/en-us/api-reference/operations/get-items
* SearchItems:  https://affiliate-program.amazon.com/creatorsapi/docs/en-us/api-reference/operations/search-items
* OffersV2:     https://affiliate-program.amazon.com/creatorsapi/docs/en-us/api-reference/resources/offersV2
* Fehler:       https://affiliate-program.amazon.com/creatorsapi/docs/en-us/troubleshooting/error-codes-and-messages
* DE-Locale:    https://affiliate-program.amazon.com/creatorsapi/docs/en-us/locale-reference/germany

Kernpunkte laut Doku:
* Token: POST (JSON) an den Login-with-Amazon-Endpunkt der Credential-Version
  (3.1 NA api.amazon.com, 3.2 EU api.amazon.co.uk – gilt für DE, 3.3 FE api.amazon.co.jp),
  ``grant_type=client_credentials``, ``scope=creatorsapi::default``; ``expires_in`` = 3600 s, Token cachen.
* API: ``https://creatorsapi.amazon/catalog/v1/{getItems,searchItems}`` (POST, JSON, lowerCamelCase),
  Header ``Authorization: Bearer …``, ``Content-Type: application/json``, ``x-marketplace: www.amazon.de``.
* GetItems: max. 10 ``itemIds`` pro Anfrage; SearchItems: ``itemCount`` 1–10, ``itemPage`` 1–10,
  Filter ``minSavingPercent`` (1–99), ``searchIndex`` je Marketplace.
* Startlimit 1 TPS / 8640 TPD; Drosselung → HTTP 429 ``ThrottleException`` mit optional ``retryAfterSeconds``.
* Offers V1 entfällt, nur ``offersV2`` (nur Buybox-/Featured-Angebote; ohne solche → „out of stock“).
"""
from __future__ import annotations

import time
from collections.abc import Callable
from datetime import UTC, datetime
from decimal import ROUND_HALF_UP, Decimal, InvalidOperation

import httpx
from pydantic_settings import BaseSettings, SettingsConfigDict

from app.config import get_settings
from app.sources.base import DealSource, SourceItem, map_category

API_BASE = "https://creatorsapi.amazon"
GET_ITEMS_PATH = "/catalog/v1/getItems"
SEARCH_ITEMS_PATH = "/catalog/v1/searchItems"
TOKEN_SCOPE = "creatorsapi::default"

# Credential-Version → Login-with-Amazon-Token-Endpunkt (Doku „Using cURL“ → Regional Endpoints)
TOKEN_URLS = {
    "3.1": "https://api.amazon.com/auth/o2/token",  # NA
    "3.2": "https://api.amazon.co.uk/auth/o2/token",  # EU (UK, DE, FR, IT, ES, …)
    "3.3": "https://api.amazon.co.jp/auth/o2/token",  # FE
}

GET_ITEMS_BATCH = 10  # Doku: itemIds „List of Non-Empty Strings (up to 10)“
SEARCH_ITEM_COUNT = 10  # Doku: itemCount „Between 1 to 10“

RESOURCES = [
    "itemInfo.title",
    "itemInfo.byLineInfo",
    "itemInfo.classifications",
    "browseNodeInfo.browseNodes",
    "browseNodeInfo.websiteSalesRank",
    "offersV2.listings.availability",
    "offersV2.listings.condition",
    "offersV2.listings.dealDetails",
    "offersV2.listings.isBuyBoxWinner",
    "offersV2.listings.merchantInfo",
    "offersV2.listings.price",
    "offersV2.listings.type",
]

# Prioritätskategorien → SearchIndex (Werte aus „Locale Reference for Germany“) + Suchbegriff.
# UNVERIFIZIERT: Ob SearchItems ganz ohne keywords/browseNodeId (nur searchIndex + minSavingPercent)
# Ergebnisse liefert, sagt die Doku nicht (alle Parameter sind „Required: No“). Wir schicken daher
# immer einen allgemeinen deutschen Suchbegriff mit; die Begriffe sind eigene Wahl, nicht aus der Doku.
PRIORITY_SEARCHES: list[tuple[str, str, str]] = [
    ("technik", "Electronics", "Elektronik"),
    ("haushalt", "HomeAndKitchen", "Haushalt"),
    ("werkzeug", "ToolsAndHomeImprovement", "Werkzeug"),
    ("garten", "GardenAndOutdoor", "Garten"),
    ("kueche", "HomeAndKitchen", "Küche"),
    ("gaming", "VideoGames", "Gaming"),
    ("baby", "Baby", "Baby"),
    ("auto", "Automotive", "Auto"),
    ("sport", "SportsAndOutdoors", "Sport"),
    ("drogerie", "HealthPersonalCare", "Drogerie"),
]

# Doku-Tabelle schreibt die Werte teils ohne Unterstrich (INSTOCK), Beispiele mit (IN_STOCK) → normalisieren.
AVAILABLE_TYPES = {"INSTOCK", "INSTOCKSCARCE", "LEADTIME"}


class AmazonCreatorsSettings(BaseSettings):
    """Eigene Konfiguration dieser Quelle (nur Umgebungsvariablen, Präfix AMAZON_CREATORS_)."""

    model_config = SettingsConfigDict(env_file=".env", env_prefix="AMAZON_CREATORS_", extra="ignore")

    client_id: str | None = None  # „Credential ID“ aus Associates Central → Creators API
    client_secret: str | None = None  # „Credential Secret“
    credential_version: str = "3.2"  # EU-Credentials (DE) laut Doku
    token_url: str | None = None  # optionaler Override; sonst aus credential_version
    api_base: str = API_BASE
    min_request_interval_s: float = 1.0  # Startlimit 1 TPS
    max_retries: int = 3
    min_saving_percent: int = 20  # SearchItems-Filter minSavingPercent
    max_candidates: int = 50
    pages_per_category: int = 1  # je Seite 10 Artikel, 1 Anfrage

    def resolved_token_url(self) -> str:
        if self.token_url:
            return self.token_url
        if self.credential_version not in TOKEN_URLS:
            raise ValueError(f"Unbekannte Creators-API-Credential-Version {self.credential_version!r} "
                             f"(erwartet {', '.join(TOKEN_URLS)})")
        return TOKEN_URLS[self.credential_version]


class AmazonCreatorsError(RuntimeError):
    def __init__(self, message: str, status: int | None = None, error_type: str | None = None):
        super().__init__(message)
        self.status = status
        self.error_type = error_type


class AmazonCreatorsRateLimited(AmazonCreatorsError):
    def __init__(self, message: str, retry_after: float | None = None):
        super().__init__(message, status=429, error_type="ThrottleException")
        self.retry_after = retry_after


# ---------------------------------------------------------------- Parsing


def money_to_cents(money: dict | None) -> int | None:
    """Money-Struct {amount (BigDecimal), currency, displayAmount} → Cent."""
    if not money or money.get("amount") is None:
        return None
    try:
        return int((Decimal(str(money["amount"])) * 100).quantize(Decimal("1"), rounding=ROUND_HALF_UP))
    except (InvalidOperation, ValueError):
        return None


def _display(node: dict | None) -> str | None:
    if isinstance(node, dict):
        v = node.get("displayValue")
        return str(v) if v else None
    return None


def _parse_time(value: str | None) -> datetime | None:
    if not value:
        return None
    try:
        dt = datetime.fromisoformat(value)
    except ValueError:
        return None
    return dt if dt.tzinfo else dt.replace(tzinfo=UTC)


def _norm(value: str | None) -> str:
    return (value or "").replace("_", "").upper()


def pick_listing(item: dict) -> dict | None:
    listings = ((item.get("offersV2") or {}).get("listings")) or []
    if not listings:
        return None
    new = [x for x in listings if _norm((x.get("condition") or {}).get("value")) in ("NEW", "")]
    pool = new or listings
    for x in pool:
        if x.get("isBuyBoxWinner"):
            return x
    return pool[0]


def _items_container(data: dict) -> list[dict]:
    # Doku uneinheitlich: GetItems-Seite zeigt "itemResults", cURL- und OffersV2-Seite "itemsResult".
    # UNVERIFIZIERT: welcher Schlüssel live kommt → beide akzeptieren.
    for key in ("itemsResult", "itemResults", "searchResult"):
        box = data.get(key)
        if isinstance(box, dict) and box.get("items"):
            return [i for i in box["items"] if isinstance(i, dict)]
    return []


def parse_item(item: dict, marketplace: str = "www.amazon.de", observed_at: datetime | None = None,
               category_hint: str | None = None) -> SourceItem | None:
    asin = item.get("asin")
    if not asin:
        return None
    t = observed_at or datetime.now(UTC)
    info = item.get("itemInfo") or {}
    title = _display(info.get("title")) or asin
    byline = info.get("byLineInfo") or {}
    brand = _display(byline.get("brand")) or _display(byline.get("manufacturer"))
    classes = info.get("classifications") or {}
    bni = item.get("browseNodeInfo") or {}
    node_names = " ".join(
        f"{n.get('displayName') or ''} {n.get('contextFreeName') or ''}" for n in (bni.get("browseNodes") or [])
        if isinstance(n, dict))
    wsr = bni.get("websiteSalesRank") or {}
    category = map_category(node_names, _display(classes.get("productGroup")), _display(classes.get("binding")),
                            wsr.get("displayName"), wsr.get("contextFreeName"))
    if category == "sonstiges" and category_hint:
        category = category_hint

    listing = pick_listing(item)
    price_cents = list_price = None
    available = False
    deal_hint = None
    valid_until = None
    if listing:
        price = listing.get("price") or {}
        price_cents = money_to_cents(price.get("money"))
        basis = price.get("savingBasis") or {}
        # Nur echter Listenpreis (UVP) als list_price; WAS_PRICE/LOWEST_PRICE sind Amazon-Referenzpreise.
        if _norm(basis.get("savingBasisType")) == "LISTPRICE":
            list_price = money_to_cents(basis.get("money"))
        avail_type = _norm((listing.get("availability") or {}).get("type"))
        # Ohne availability-Angabe, aber mit Preis: als verfügbar werten (Featured Offer existiert).
        available = price_cents is not None and price_cents > 0 and (avail_type in AVAILABLE_TYPES or avail_type == "")
        deal = listing.get("dealDetails")
        # Doku: listing.type LIGHTNING_DEAL = Blitzangebot. Andere dealDetails (z.B. „Limited time deal“)
        # bleiben bewusst DealType.DEAL. UNVERIFIZIERT: Bei accessType PRIME_EXCLUSIVE ist unklar, ob
        # price.money bereits der Prime-Preis ist.
        if _norm(listing.get("type")) == "LIGHTNINGDEAL":
            deal_hint = "blitzangebot"
        if isinstance(deal, dict):
            valid_until = _parse_time(deal.get("endTime"))

    # UNVERIFIZIERT: Bewertungen – die cURL-Beispielantwort enthält "customerReviews", die Doku listet aber
    # keine anforderbare Resource dafür → rating/review_count bleiben leer.
    sales_rank = wsr.get("salesRank")
    try:
        sales_rank = int(sales_rank) if sales_rank is not None else None
    except (TypeError, ValueError):
        sales_rank = None

    return SourceItem(
        merchant="amazon_de",
        external_id=asin,
        title=title,
        brand=brand,
        # Kanonische URL wie bei Keepa; Affiliate-Link baut domain/affiliate.py.
        product_url=f"https://{marketplace}/dp/{asin}",
        category=category,
        price_cents=price_cents if available and price_cents else 0,
        observed_at=t,
        available=available,
        list_price_cents=list_price,
        sales_rank=sales_rank,
        deal_hint=deal_hint,
        valid_until=valid_until,
        source="amazon",
    )


# ---------------------------------------------------------------- Quelle


class AmazonCreatorsSource(DealSource):
    name = "amazon"

    def __init__(self, client: httpx.Client | None = None, settings: AmazonCreatorsSettings | None = None,
                 sleep: Callable[[float], None] = time.sleep, clock: Callable[[], float] = time.monotonic):
        self.cfg = settings or AmazonCreatorsSettings()
        s = get_settings()
        self.partner_tag = s.amazon_partner_tag
        self.marketplace = s.amazon_marketplace  # "www.amazon.de" (Doku: Marketplace für DE)
        self.client = client or httpx.Client(timeout=30)
        self._sleep = sleep
        self._clock = clock
        self._token: str | None = None
        self._token_expires_at = 0.0
        self._last_request_at: float | None = None
        self.token_requests = 0  # für Monitoring/Tests

    def is_configured(self) -> bool:
        return bool(self.cfg.client_id and self.cfg.client_secret and self.partner_tag)

    # ---------------------------------------------------- OAuth
    def _access_token(self, force: bool = False) -> str:
        now = self._clock()
        if not force and self._token and now < self._token_expires_at:
            return self._token
        r = self.client.post(self.cfg.resolved_token_url(), json={
            "grant_type": "client_credentials",
            "client_id": self.cfg.client_id,
            "client_secret": self.cfg.client_secret,
            "scope": TOKEN_SCOPE,
        }, headers={"Content-Type": "application/json"})
        self.token_requests += 1
        if r.status_code != 200:
            # Antworttext kann Fehlercodes enthalten, aber nie unser Secret
            raise AmazonCreatorsError(f"Creators-API-Token fehlgeschlagen (HTTP {r.status_code}): {r.text[:200]}",
                                      status=r.status_code)
        data = r.json()
        token = data.get("access_token")
        if not token:
            raise AmazonCreatorsError("Creators-API-Token: keine access_token in Antwort")
        expires_in = float(data.get("expires_in") or 3600)
        # 60 s (bzw. 10 % bei kurzen Laufzeiten) vor Ablauf erneuern
        self._token = token
        self._token_expires_at = now + max(expires_in - min(60.0, expires_in * 0.1), 0.0)
        return token

    # ---------------------------------------------------- HTTP
    def _throttle(self) -> None:
        gap = self.cfg.min_request_interval_s
        if gap <= 0 or self._last_request_at is None:
            return
        wait = self._last_request_at + gap - self._clock()
        if wait > 0:
            self._sleep(wait)

    @staticmethod
    def _retry_after(r: httpx.Response) -> float | None:
        try:
            body = r.json()
            if isinstance(body, dict) and body.get("retryAfterSeconds") is not None:
                return float(body["retryAfterSeconds"])
        except ValueError:
            pass
        h = r.headers.get("retry-after")
        if h:
            try:
                return float(h)
            except ValueError:
                return None
        return None

    def _post(self, path: str, payload: dict) -> dict:
        refreshed = False
        attempt = 0
        while True:
            token = self._access_token()
            self._throttle()
            r = self.client.post(f"{self.cfg.api_base}{path}", json=payload, headers={
                "Authorization": f"Bearer {token}",
                "Content-Type": "application/json",
                "x-marketplace": self.marketplace,
            })
            self._last_request_at = self._clock()
            if r.status_code == 200:
                return r.json()
            if r.status_code == 401 and not refreshed:
                # TokenExpired/InvalidToken → einmal neu holen
                self._token = None
                refreshed = True
                continue
            if r.status_code == 429 or r.status_code >= 500:
                retry_after = self._retry_after(r)
                if attempt >= self.cfg.max_retries:
                    if r.status_code == 429:
                        raise AmazonCreatorsRateLimited(
                            f"Creators API gedrosselt (429) nach {attempt} Wiederholungen", retry_after)
                    raise AmazonCreatorsError(f"Creators API HTTP {r.status_code}", status=r.status_code)
                delay = retry_after if retry_after is not None else min(2.0 ** attempt, 30.0)
                self._sleep(min(delay, 120.0))
                attempt += 1
                continue
            err_type = None
            try:
                err_type = (r.json() or {}).get("type")
            except ValueError:
                pass
            raise AmazonCreatorsError(f"Creators API HTTP {r.status_code}: {r.text[:300]}",
                                      status=r.status_code, error_type=err_type)

    # ---------------------------------------------------- Operationen
    def get_items(self, asins: list[str]) -> list[SourceItem]:
        out: list[SourceItem] = []
        unique = list(dict.fromkeys(a for a in asins if a))
        for i in range(0, len(unique), GET_ITEMS_BATCH):
            chunk = unique[i:i + GET_ITEMS_BATCH]
            data = self._post(GET_ITEMS_PATH, {
                "itemIds": chunk,
                "itemIdType": "ASIN",
                "condition": "New",
                "marketplace": self.marketplace,
                "partnerTag": self.partner_tag,
                "resources": RESOURCES,
            })
            t = datetime.now(UTC)
            for raw in _items_container(data):
                it = parse_item(raw, self.marketplace, t)
                if it:
                    out.append(it)
        return out

    def search_items(self, search_index: str, keywords: str, page: int = 1,
                     category_hint: str | None = None) -> list[SourceItem]:
        payload = {
            "keywords": keywords,
            "searchIndex": search_index,
            "itemCount": SEARCH_ITEM_COUNT,
            "itemPage": page,
            "condition": "New",
            "availability": "Available",
            "marketplace": self.marketplace,
            "partnerTag": self.partner_tag,
            "resources": RESOURCES,
        }
        if self.cfg.min_saving_percent > 0:
            payload["minSavingPercent"] = min(self.cfg.min_saving_percent, 99)
        data = self._post(SEARCH_ITEMS_PATH, payload)
        t = datetime.now(UTC)
        return [it for raw in _items_container(data)
                if (it := parse_item(raw, self.marketplace, t, category_hint)) and it.available]

    # ---------------------------------------------------- DealSource
    def fetch_candidates(self) -> list[SourceItem]:
        seen: dict[str, SourceItem] = {}
        for cat, index, kw in PRIORITY_SEARCHES:
            for page in range(1, max(1, min(self.cfg.pages_per_category, 10)) + 1):
                try:
                    found = self.search_items(index, kw, page, category_hint=cat)
                except AmazonCreatorsRateLimited:
                    return list(seen.values())[: self.cfg.max_candidates]  # Tageslimit/Drossel → abbrechen
                for it in found:
                    seen.setdefault(it.external_id, it)
                if len(seen) >= self.cfg.max_candidates:
                    return list(seen.values())[: self.cfg.max_candidates]
                if len(found) < SEARCH_ITEM_COUNT:
                    break
        return list(seen.values())

    def fetch_current(self, external_ids: list[str]) -> dict[str, SourceItem]:
        return {it.external_id: it for it in self.get_items(external_ids)}
