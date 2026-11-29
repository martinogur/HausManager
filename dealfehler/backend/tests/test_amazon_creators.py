"""Tests für die Amazon-Creators-API-Quelle. Fixtures orientieren sich an den Doku-Beispielen
(get-started/using-curl, api-reference/operations/get-items, api-reference/resources/offersV2)."""
import json

import httpx
import pytest

from app.sources.amazon_creators import (
    GET_ITEMS_BATCH,
    AmazonCreatorsRateLimited,
    AmazonCreatorsSettings,
    AmazonCreatorsSource,
    money_to_cents,
    parse_item,
)

TOKEN_URL_EU = "https://api.amazon.co.uk/auth/o2/token"


def token_response(expires_in=3600):
    # Doku: Antwort des Token-Endpunkts
    return {"access_token": "Atc|MQICIJvSKVTZ-test", "scope": "creatorsapi::default", "token_type": "bearer",
            "expires_in": expires_in}


def offer_item(asin="B00MNV8E0C", amount=59.49, basis=69.99, avail="IN_STOCK", listing_type="LIGHTNING_DEAL"):
    # Aufbau wie OffersV2-Sample-Response, auf DE/EUR übertragen
    return {
        "asin": asin,
        "detailPageURL": f"https://www.amazon.de/dp/{asin}?tag=dealfehler-21&linkCode=ogi&th=1&psc=1",
        "browseNodeInfo": {"browseNodes": [{"id": "1", "displayName": "Akkuschrauber",
                                            "contextFreeName": "Werkzeug Akkuschrauber", "isRoot": False}],
                           "websiteSalesRank": {"displayName": "Baumarkt", "contextFreeName": "Baumarkt",
                                                "salesRank": 123}},
        "itemInfo": {
            "title": {"displayValue": "Bosch Akkuschrauber 18V", "label": "Title", "locale": "de_DE"},
            "byLineInfo": {"brand": {"displayValue": "Bosch", "label": "Brand", "locale": "de_DE"}},
            "classifications": {"productGroup": {"displayValue": "Baumarkt", "label": "ProductGroup",
                                                 "locale": "de_DE"}},
        },
        "offersV2": {"listings": [{
            "availability": {"maxOrderQuantity": 1, "minOrderQuantity": 1, "type": avail},
            "condition": {"conditionNote": "", "subCondition": "Unknown", "value": "New"},
            "dealDetails": {"accessType": "PRIME_EXCLUSIVE", "endTime": "2024-11-06T05:35Z", "percentClaimed": 38,
                            "startTime": "2024-11-05T18:05Z"},
            "isBuyBoxWinner": True,
            "merchantInfo": {"name": "Amazon.de"},
            "price": {
                "money": {"amount": amount, "currency": "EUR", "displayAmount": f"{amount} €"},
                "savingBasis": {"money": {"amount": basis, "currency": "EUR", "displayAmount": f"{basis} €"},
                                "savingBasisType": "LIST_PRICE", "savingBasisTypeLabel": "UVP"},
                "savings": {"money": {"amount": round(basis - amount, 2), "currency": "EUR"}, "percentage": 15},
            },
            "type": listing_type,
            "violatesMAP": False,
        }]},
        "parentASIN": None,
    }


class Clock:
    def __init__(self):
        self.t = 1000.0

    def __call__(self):
        return self.t


def make_source(handler, clock=None, sleeps=None, **cfg):
    clock = clock or Clock()
    sleeps = sleeps if sleeps is not None else []

    def sleep(s):
        sleeps.append(s)
        clock.t += s

    settings = AmazonCreatorsSettings(client_id="cid", client_secret="csecret", **cfg)
    client = httpx.Client(transport=httpx.MockTransport(handler))
    return AmazonCreatorsSource(client=client, settings=settings, sleep=sleep, clock=clock)


def test_token_request_and_headers():
    seen = []

    def h(req: httpx.Request):
        seen.append(req)
        if str(req.url) == TOKEN_URL_EU:
            return httpx.Response(200, json=token_response())
        return httpx.Response(200, json={"itemsResult": {"items": [offer_item()]}})

    src = make_source(h)
    assert src.is_configured()
    res = src.fetch_current(["B00MNV8E0C"])
    tok, api = seen
    assert tok.method == "POST" and tok.headers["content-type"] == "application/json"
    assert json.loads(tok.content) == {"grant_type": "client_credentials", "client_id": "cid",
                                       "client_secret": "csecret", "scope": "creatorsapi::default"}
    assert str(api.url) == "https://creatorsapi.amazon/catalog/v1/getItems"
    assert api.headers["authorization"] == "Bearer Atc|MQICIJvSKVTZ-test"
    assert api.headers["x-marketplace"] == "www.amazon.de"
    body = json.loads(api.content)
    assert body["itemIds"] == ["B00MNV8E0C"] and body["partnerTag"] == "dealfehler-21"
    assert body["marketplace"] == "www.amazon.de" and "offersV2.listings.price" in body["resources"]
    assert "B00MNV8E0C" in res


def test_token_url_by_version_and_override():
    assert AmazonCreatorsSettings(credential_version="3.1").resolved_token_url() == "https://api.amazon.com/auth/o2/token"
    assert AmazonCreatorsSettings().resolved_token_url() == TOKEN_URL_EU
    assert AmazonCreatorsSettings(token_url="https://x.example/t").resolved_token_url() == "https://x.example/t"
    with pytest.raises(ValueError):
        AmazonCreatorsSettings(credential_version="2.0").resolved_token_url()


def test_not_configured_without_credentials():
    src = AmazonCreatorsSource(client=httpx.Client(transport=httpx.MockTransport(lambda r: httpx.Response(500))),
                               settings=AmazonCreatorsSettings(client_id=None, client_secret=None))
    assert not src.is_configured()


def test_token_cache_and_refresh_before_expiry():
    clock = Clock()

    def h(req):
        if str(req.url) == TOKEN_URL_EU:
            return httpx.Response(200, json=token_response())
        return httpx.Response(200, json={"itemsResult": {"items": [offer_item()]}})

    src = make_source(h, clock=clock, min_request_interval_s=0)
    src.fetch_current(["B00MNV8E0C"])
    src.fetch_current(["B00MNV8E0C"])
    assert src.token_requests == 1  # gecacht
    clock.t += 3600 - 30  # kurz vor Ablauf (Puffer 60 s) → neu holen
    src.fetch_current(["B00MNV8E0C"])
    assert src.token_requests == 2


def test_401_refreshes_token_once():
    calls = {"api": 0}

    def h(req):
        if str(req.url) == TOKEN_URL_EU:
            return httpx.Response(200, json=token_response())
        calls["api"] += 1
        if calls["api"] == 1:
            return httpx.Response(401, json={"type": "UnauthorizedException", "message": "Authentication token has expired.",
                                             "reason": "TokenExpired"})
        return httpx.Response(200, json={"itemsResult": {"items": [offer_item()]}})

    src = make_source(h, min_request_interval_s=0)
    assert "B00MNV8E0C" in src.fetch_current(["B00MNV8E0C"])
    assert src.token_requests == 2 and calls["api"] == 2


def test_get_items_parsing():
    def h(req):
        if str(req.url) == TOKEN_URL_EU:
            return httpx.Response(200, json=token_response())
        # Doku GetItems-Beispiel: Container "itemResults" + Teilfehler ItemNotAccessible
        return httpx.Response(200, json={
            "errors": [{"code": "ItemNotAccessible",
                        "message": "The ItemId B01180YUXS is not accessible through the Creators API."}],
            "itemResults": {"items": [offer_item()]}})

    src = make_source(h)
    res = src.fetch_current(["B00MNV8E0C", "B01180YUXS"])
    assert set(res) == {"B00MNV8E0C"}  # nicht zugängliche ASIN fehlt → Aufrufer wertet als abgelaufen
    it = res["B00MNV8E0C"]
    assert it.source == "amazon" and it.merchant == "amazon_de"
    assert it.price_cents == 5949 and it.list_price_cents == 6999 and it.available
    assert it.title == "Bosch Akkuschrauber 18V" and it.brand == "Bosch"
    assert it.category == "werkzeug" and it.sales_rank == 123
    assert it.product_url == "https://www.amazon.de/dp/B00MNV8E0C"
    assert it.deal_hint == "blitzangebot" and it.valid_until.isoformat() == "2024-11-06T05:35:00+00:00"


def test_get_items_batches_of_ten():
    batches = []

    def h(req):
        if str(req.url) == TOKEN_URL_EU:
            return httpx.Response(200, json=token_response())
        ids = json.loads(req.content)["itemIds"]
        batches.append(ids)
        return httpx.Response(200, json={"itemsResult": {"items": [offer_item(a) for a in ids]}})

    sleeps = []
    src = make_source(h, sleeps=sleeps)
    asins = [f"B0TEST{i:04d}" for i in range(23)]
    res = src.fetch_current(asins)
    assert [len(b) for b in batches] == [GET_ITEMS_BATCH, GET_ITEMS_BATCH, 3]
    assert len(res) == 23
    assert sleeps and all(s <= 1.0 for s in sleeps)  # 1-TPS-Drossel zwischen den Anfragen


def test_429_backoff_then_success():
    calls = {"api": 0}

    def h(req):
        if str(req.url) == TOKEN_URL_EU:
            return httpx.Response(200, json=token_response())
        calls["api"] += 1
        if calls["api"] == 1:
            return httpx.Response(429, json={"type": "ThrottleException", "retryAfterSeconds": 7,
                                             "message": "The request was denied due to request throttling."})
        if calls["api"] == 2:
            return httpx.Response(429, json={"type": "ThrottleException", "message": "throttled"})
        return httpx.Response(200, json={"itemsResult": {"items": [offer_item()]}})

    sleeps = []
    src = make_source(h, sleeps=sleeps, min_request_interval_s=0)
    assert "B00MNV8E0C" in src.fetch_current(["B00MNV8E0C"])
    assert sleeps == [7.0, 2.0]  # retryAfterSeconds aus der Antwort, danach exponentiell


def test_429_gives_up_after_max_retries():
    def h(req):
        if str(req.url) == TOKEN_URL_EU:
            return httpx.Response(200, json=token_response())
        return httpx.Response(429, headers={"Retry-After": "3"}, json={"type": "ThrottleException"})

    sleeps = []
    src = make_source(h, sleeps=sleeps, min_request_interval_s=0, max_retries=2)
    with pytest.raises(AmazonCreatorsRateLimited) as ei:
        src.fetch_current(["B00MNV8E0C"])
    assert ei.value.retry_after == 3.0 and sleeps == [3.0, 3.0]


def test_unavailable_offer():
    out_of_stock = offer_item("B0OOS00001", avail="OUT_OF_STOCK", listing_type=None)
    no_offer = offer_item("B0NOOFFER1")
    no_offer["offersV2"] = None  # Doku: ohne Featured Offer kein Angebot

    def h(req):
        if str(req.url) == TOKEN_URL_EU:
            return httpx.Response(200, json=token_response())
        return httpx.Response(200, json={"itemsResult": {"items": [out_of_stock, no_offer]}})

    res = make_source(h).fetch_current(["B0OOS00001", "B0NOOFFER1"])
    for asin in ("B0OOS00001", "B0NOOFFER1"):
        assert not res[asin].available and res[asin].price_cents == 0
    assert res["B0OOS00001"].deal_hint is None


def test_fetch_candidates_search_items():
    bodies = []

    def h(req):
        if str(req.url) == TOKEN_URL_EU:
            return httpx.Response(200, json=token_response())
        assert str(req.url) == "https://creatorsapi.amazon/catalog/v1/searchItems"
        body = json.loads(req.content)
        bodies.append(body)
        if body["searchIndex"] == "Electronics":
            item = offer_item("B0TECH0001")
            item["browseNodeInfo"] = None
            item["itemInfo"]["classifications"] = None
            return httpx.Response(200, json={"searchResult": {"items": [item, offer_item("B0OOS", avail="OUT_OF_STOCK")],
                                                              "totalResultCount": 2}})
        return httpx.Response(200, json={"searchResult": {"items": [], "totalResultCount": 0}})

    src = make_source(h, min_request_interval_s=0)
    items = src.fetch_candidates()
    assert [i.external_id for i in items] == ["B0TECH0001"]  # nicht verfügbare werden verworfen
    assert items[0].category == "technik"  # Kategorie aus der Suche als Fallback
    assert len(bodies) == 10
    assert {b["searchIndex"] for b in bodies} >= {"Electronics", "ToolsAndHomeImprovement", "HealthPersonalCare"}
    assert all(b["minSavingPercent"] == 20 and b["itemCount"] == 10 and b["partnerTag"] == "dealfehler-21"
               for b in bodies)


def test_money_and_list_price_rules():
    assert money_to_cents({"amount": 10.5, "currency": "EUR"}) == 1050
    assert money_to_cents({"amount": "19.995"}) == 2000
    assert money_to_cents(None) is None
    it = offer_item()
    it["offersV2"]["listings"][0]["price"]["savingBasis"]["savingBasisType"] = "WAS_PRICE"
    assert parse_item(it).list_price_cents is None
