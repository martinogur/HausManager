"""Pinterest-Werbe-Agent: Client-Protokoll (httpx.MockTransport) und Sicherheitsregeln des Agenten."""
import json
from datetime import timedelta

import httpx
import pytest

from app.agents.ads import AdsConfig, PinterestAdsAgent, spent_eur
from app.agents.base import run_agent
from app.config import get_settings
from app.models import AffiliateLink, Click, CostEntry, Deal, Platform, Product, Publication
from app.models import DealStatus as DS
from app.models import PublicationStatus as PS
from app.publishers.pinterest_ads import PinterestAdsClient, PinterestAdsError, eur_to_micro

BASE = "https://api.pinterest.com/v5"


class FakeAdsApi:
    """Simuliert die benötigten Ads-Endpunkte und protokolliert alle Aufrufe."""

    def __init__(self, currency="EUR"):
        self.calls: list[tuple[str, str, object]] = []
        self.currency = currency
        self.analytics_rows: list[dict] = []
        self.n = 0

    def __call__(self, req: httpx.Request) -> httpx.Response:
        body = json.loads(req.content) if req.content else None
        path = req.url.path.removeprefix("/v5")
        self.calls.append((req.method, path, body if body is not None else dict(req.url.params.multi_items())))
        assert req.headers["Authorization"] == "Bearer tok"
        if req.method == "GET" and path == "/ad_accounts/123":
            return httpx.Response(200, json={"id": "123", "currency": self.currency, "name": "DF"})
        if req.method == "GET" and path == "/ad_accounts/123/ads/analytics":
            return httpx.Response(200, json=self.analytics_rows)
        if req.method == "POST":
            self.n += 1
            prefix = {"/ad_accounts/123/campaigns": "C", "/ad_accounts/123/ad_groups": "AG",
                      "/ad_accounts/123/ads": "A"}[path]
            return httpx.Response(200, json={"items": [{"data": {**body[0], "id": f"{prefix}{self.n}"}}]})
        if req.method == "PATCH":
            return httpx.Response(200, json={"items": [{"data": {"id": body[0]["id"], "status": body[0]["status"]}}]})
        return httpx.Response(404, json={"code": 404, "message": "not found"})

    def by(self, method, suffix):
        return [c for c in self.calls if c[0] == method and c[1].endswith(suffix)]


def make_client(api, token="tok", account="123"):
    return PinterestAdsClient(token=token, ad_account_id=account,
                              client=httpx.Client(transport=httpx.MockTransport(api), base_url=BASE))


# ---------------------------------------------------------------- Client
def test_client_creates_paused_campaign_adgroup_ad_with_germany_targeting():
    api = FakeAdsApi()
    c = make_client(api)
    cid = c.create_campaign("Test", eur_to_micro(5))
    agid = c.create_ad_group(cid, "Test", eur_to_micro(0.3))
    aid = c.create_ad(agid, "987654321", "Test")
    assert (cid, agid, aid) == ("C1", "AG2", "A3")
    camp = api.by("POST", "/campaigns")[0][2][0]
    assert camp["status"] == "PAUSED" and camp["objective_type"] == "CONSIDERATION"
    assert camp["daily_spend_cap"] == 5_000_000 and camp["is_campaign_budget_optimization"] is True
    ag = api.by("POST", "/ad_groups")[0][2][0]
    assert ag["status"] == "PAUSED" and ag["campaign_id"] == "C1" and ag["billable_event"] == "CLICKTHROUGH"
    assert ag["budget_type"] == "CBO_ADGROUP" and ag["bid_in_micro_currency"] == 300_000
    assert ag["targeting_spec"] == {"LOCATION": ["DE"], "LOCALE": ["de"]}
    assert ag["auto_targeting_enabled"] is False
    ad = api.by("POST", "/ads")[0][2][0]
    assert ad == {"ad_group_id": "AG2", "pin_id": "987654321", "creative_type": "REGULAR", "name": "Test",
                  "status": "PAUSED"}


def test_client_status_and_analytics():
    api = FakeAdsApi()
    api.analytics_rows = [{"AD_ID": "A1", "DATE": "2026-11-25", "SPEND_IN_MICRO_DOLLAR": 1_250_000,
                           "PAID_IMPRESSION": 400, "TOTAL_CLICKTHROUGH": 9},
                          {"AD_ID": "A1", "DATE": "2026-11-24"}]  # fehlende Spalten → 0
    c = make_client(api)
    c.set_ad_status("A1", "PAUSED")
    assert api.by("PATCH", "/ads")[0][2] == [{"id": "A1", "status": "PAUSED"}]
    rows = c.ad_analytics(["A1"], "2026-11-24", "2026-11-25")
    assert rows[0].spend_micro == 1_250_000 and rows[0].clicks == 9 and rows[0].impressions == 400
    assert rows[1].spend_micro == 0 and rows[1].clicks == 0
    params = api.by("GET", "/ads/analytics")[0][2]
    assert params["columns"] == "AD_ID,SPEND_IN_MICRO_DOLLAR,PAID_IMPRESSION,TOTAL_CLICKTHROUGH"
    assert params["ad_ids"] == "A1" and params["granularity"] == "DAY"
    assert c.currency() == "EUR"


def test_client_errors():
    def h(req):
        if req.url.path.endswith("/campaigns"):
            return httpx.Response(200, json={"items": [{"exceptions": [{"code": 2, "message": "budget too low"}]}]})
        return httpx.Response(429, headers={"retry-after": "120"}, json={"code": 8, "message": "rate"})

    c = PinterestAdsClient(token="tok", ad_account_id="123",
                           client=httpx.Client(transport=httpx.MockTransport(h), base_url=BASE))
    with pytest.raises(PinterestAdsError, match="budget too low"):
        c.create_campaign("x", 1)
    with pytest.raises(PinterestAdsError) as e:
        c.set_ad_status("A1", "PAUSED")
    assert e.value.rate_limited and e.value.retry_after_s == 120


# ---------------------------------------------------------------- Agent
@pytest.fixture
def ads_env(monkeypatch):
    for k, v in {"PINTEREST_AD_ACCOUNT_ID": "123", "PINTEREST_ADS_DAILY_BUDGET_EUR": "10",
                 "PINTEREST_ADS_MONTHLY_BUDGET_EUR": "200", "PINTEREST_ADS_PER_AD_DAILY_EUR": "4",
                 "PINTEREST_ADS_MAX_NEW_PER_RUN": "5"}.items():
        monkeypatch.setenv(k, v)
    monkeypatch.delenv("PINTEREST_ADS_AUTO_ACTIVATE", raising=False)
    return monkeypatch


def make_pub(db, clock, asin, *, score=80, clicks=3, status=DS.PUBLISHED, days_ago=2,
             caption="Anzeige (Affiliate-Link). Testprodukt für 19,99 €.") -> Publication:
    prod = Product(external_id=asin, title=f"Produkt {asin}", product_url=f"https://www.amazon.de/dp/{asin}",
                   source="fake", category="technik")
    deal = Deal(product=prod, slug=f"deal-{asin}", status=status, current_price_cents=1999, score=score,
                fingerprint=asin)
    link = AffiliateLink(deal=deal, network="amazon", channel="pinterest", url=f"https://www.amazon.de/dp/{asin}?tag=x")
    pub = Publication(deal=deal, platform=Platform.PINTEREST, format="pin", status=PS.PUBLISHED, caption=caption,
                      price_cents_at_creation=1999, content_hash=f"h-{asin}", external_id="9" + "".join(ch for ch in asin if ch.isdigit()),
                      published_at=clock() - timedelta(days=days_ago), metrics={})
    db.add_all([prod, deal, link, pub])
    db.flush()
    for _ in range(clicks):
        db.add(Click(link_id=link.id, deal_id=deal.id, channel="pinterest", publication_id=pub.id))
    db.commit()
    return pub


def test_budget_zero_does_nothing(db, ctx, clock, monkeypatch):
    monkeypatch.delenv("PINTEREST_ADS_DAILY_BUDGET_EUR", raising=False)
    monkeypatch.setenv("PINTEREST_ADS_MONTHLY_BUDGET_EUR", "100")
    make_pub(db, clock, "B000000001", clicks=10)
    api = FakeAdsApi()
    run = run_agent(db, PinterestAdsAgent(client=make_client(api)), ctx)
    assert run.status == "ok" and run.stats["created"] == 0 and "Werbebudget" in run.stats["skipped"]
    assert api.calls == []
    assert all(not (p.metrics or {}).get("ads") for p in db.query(Publication).all())


def test_creates_paused_ads_for_top_clicked_pins_only_for_eligible(db, ctx, clock, ads_env):
    top = make_pub(db, clock, "B000000001", clicks=9)
    second = make_pub(db, clock, "B000000002", clicks=2)
    make_pub(db, clock, "B000000003", clicks=20, score=70)  # Score zu niedrig
    make_pub(db, clock, "B000000004", clicks=20, days_ago=20)  # älter als 14 Tage
    make_pub(db, clock, "B000000005", clicks=20, status=DS.PRICE_CHANGED)  # Deal nicht aktiv
    make_pub(db, clock, "B000000006", clicks=20, caption="Super Deal ohne Kennzeichnung")  # keine Werbekennzeichnung
    ads_env.setenv("PINTEREST_ADS_MAX_NEW_PER_RUN", "1")
    api = FakeAdsApi()
    run = run_agent(db, PinterestAdsAgent(client=make_client(api)), ctx)
    assert run.status == "ok", run.error
    assert run.stats["created"] == 1 and run.stats["created_publications"] == [top.id]
    db.refresh(top)
    a = top.metrics["ads"]
    assert a["state"] == "paused" and a["status"] == "PAUSED" and a["campaign_id"].startswith("C")
    assert a["ad_id"].startswith("A") and a["pin_id"] == top.external_id and a["daily_cap_eur"] == 4.0
    assert {c[2][0]["status"] for c in api.calls if c[0] == "POST"} == {"PAUSED"}
    assert api.by("POST", "/ads")[0][2][0]["pin_id"] == top.external_id
    # nächster Lauf: zweitbester Pin, keine Doppelkampagne für den ersten
    run2 = run_agent(db, PinterestAdsAgent(client=make_client(api)), ctx)
    assert run2.stats["created_publications"] == [second.id]
    assert len(api.by("POST", "/campaigns")) == 2


def test_auto_activate_creates_active(db, ctx, clock, ads_env):
    ads_env.setenv("PINTEREST_ADS_AUTO_ACTIVATE", "true")
    p = make_pub(db, clock, "B000000001")
    api = FakeAdsApi()
    run_agent(db, PinterestAdsAgent(client=make_client(api)), ctx)
    db.refresh(p)
    assert p.metrics["ads"]["status"] == "ACTIVE"
    assert {c[2][0]["status"] for c in api.calls if c[0] == "POST"} == {"ACTIVE"}


def test_daily_budget_limits_number_of_campaigns(db, ctx, clock, ads_env):
    for i in range(5):
        make_pub(db, clock, f"B00000001{i}", clicks=5 - i)
    api = FakeAdsApi()
    run = run_agent(db, PinterestAdsAgent(client=make_client(api)), ctx)
    # Tagesbudget 10 €, 4 € je Kampagne → höchstens 2 Kampagnen (8 €), die dritte (12 €) wird verweigert
    assert run.stats["created"] == 2 and run.stats["skipped"] == "Tagesbudget ausgeschöpft"
    caps = [c[2][0]["daily_spend_cap"] for c in api.by("POST", "/campaigns")]
    assert sum(caps) <= eur_to_micro(10)


def test_spend_recorded_and_budget_reached_pauses(db, ctx, clock, ads_env):
    p = make_pub(db, clock, "B000000001")
    api = FakeAdsApi()
    agent = PinterestAdsAgent(client=make_client(api))
    run_agent(db, agent, ctx)
    db.refresh(p)
    ad_id = p.metrics["ads"]["ad_id"]
    day = clock().date().isoformat()
    api.analytics_rows = [{"AD_ID": ad_id, "DATE": day, "SPEND_IN_MICRO_DOLLAR": 3_500_000,
                           "PAID_IMPRESSION": 1000, "TOTAL_CLICKTHROUGH": 12}]
    run = run_agent(db, agent, ctx)
    assert run.stats["spend_entries"] == 1
    entries = db.query(CostEntry).filter_by(provider="pinterest_ads").all()
    assert len(entries) == 1 and entries[0].units["eur"] == 3.5 and entries[0].units["date"] == day
    assert spent_eur(db, day=day) == 3.5
    # gleicher Stand erneut → keine Doppelbuchung; danach steigt die Ausgabe über das Tagesbudget
    run_agent(db, agent, ctx)
    assert db.query(CostEntry).filter_by(provider="pinterest_ads").count() == 1
    api.analytics_rows[0]["SPEND_IN_MICRO_DOLLAR"] = 10_200_000
    run = run_agent(db, agent, ctx)
    assert spent_eur(db, day=day) == pytest.approx(10.2)
    assert run.stats["paused"] == 1 and "Tagesbudget erreicht" in run.stats["skipped"]
    db.refresh(p)
    assert p.metrics["ads"]["state"] == "stopped" and p.metrics["ads"]["spend_eur"] == 10.2
    assert api.by("PATCH", "/ads")[-1][2] == [{"id": ad_id, "status": "PAUSED"}]


def test_monthly_budget_blocks_new_ads(db, ctx, clock, ads_env):
    ads_env.setenv("PINTEREST_ADS_MONTHLY_BUDGET_EUR", "50")
    db.add(CostEntry(provider="pinterest_ads", operation="ad_spend", cost_usd=50,
                     units={"date": (clock() - timedelta(days=3)).date().isoformat(), "eur": 48.0}))
    db.commit()
    make_pub(db, clock, "B000000001")
    api = FakeAdsApi()
    run = run_agent(db, PinterestAdsAgent(client=make_client(api)), ctx)
    assert run.stats["created"] == 0 and run.stats["skipped"] == "Monatsbudget ausgeschöpft"
    assert api.by("POST", "/campaigns") == []


@pytest.mark.parametrize("new_status", [DS.PRICE_CHANGED, DS.EXPIRED])
def test_price_change_pauses_ad_immediately(db, ctx, clock, ads_env, new_status):
    p = make_pub(db, clock, "B000000001")
    api = FakeAdsApi()
    agent = PinterestAdsAgent(client=make_client(api))
    run_agent(db, agent, ctx)
    db.refresh(p)
    ad_id, camp_id = p.metrics["ads"]["ad_id"], p.metrics["ads"]["campaign_id"]
    p.deal.status = new_status
    db.commit()
    run = run_agent(db, agent, ctx)
    assert run.status == "ok" and run.stats["paused"] == 1
    assert api.by("PATCH", "/ads")[0][2] == [{"id": ad_id, "status": "PAUSED"}]
    assert api.by("PATCH", "/campaigns")[0][2] == [{"id": camp_id, "status": "PAUSED"}]
    db.refresh(p)
    assert p.metrics["ads"]["state"] == "stopped" and new_status.value in p.metrics["ads"]["stop_reason"]
    # kein erneutes Bewerben
    run_agent(db, agent, ctx)
    assert len(api.by("POST", "/campaigns")) == 1


def test_price_differs_from_ad_creation_pauses(db, ctx, clock, ads_env):
    p = make_pub(db, clock, "B000000001")
    api = FakeAdsApi()
    agent = PinterestAdsAgent(client=make_client(api))
    run_agent(db, agent, ctx)
    p.deal.current_price_cents = 2499
    db.commit()
    run = run_agent(db, agent, ctx)
    assert run.stats["paused"] == 1
    db.refresh(p)
    assert p.metrics["ads"]["stop_reason"] == "Preis geändert"


def test_budget_set_to_zero_pauses_running_ads(db, ctx, clock, ads_env):
    p = make_pub(db, clock, "B000000001")
    api = FakeAdsApi()
    agent = PinterestAdsAgent(client=make_client(api))
    run_agent(db, agent, ctx)
    ads_env.setenv("PINTEREST_ADS_DAILY_BUDGET_EUR", "0")
    run = run_agent(db, agent, ctx)
    assert run.stats["paused"] == 1
    db.refresh(p)
    assert p.metrics["ads"]["state"] == "stopped"


def test_wrong_currency_blocks(db, ctx, clock, ads_env):
    make_pub(db, clock, "B000000001")
    api = FakeAdsApi(currency="USD")
    run = run_agent(db, PinterestAdsAgent(client=make_client(api)), ctx)
    assert run.stats["created"] == 0 and "USD" in run.stats["skipped"]
    assert api.by("POST", "/campaigns") == []


def test_dry_run_makes_no_http_calls(db, ctx, clock, ads_env, monkeypatch):
    monkeypatch.setattr(get_settings(), "dry_run", True)
    p = make_pub(db, clock, "B000000001")

    def forbidden(req):
        raise AssertionError(f"HTTP im DRY_RUN: {req.method} {req.url}")

    agent = PinterestAdsAgent(client=PinterestAdsClient(
        token="tok", ad_account_id="123", client=httpx.Client(transport=httpx.MockTransport(forbidden), base_url=BASE)))
    run = run_agent(db, agent, ctx)
    assert run.status == "ok", run.error
    assert run.stats["dry_run"] is True and run.stats["created"] == 1
    db.refresh(p)
    assert p.metrics["ads"]["dry_run"] is True and "ad_id" not in p.metrics["ads"]
    # zweiter Lauf: keine doppelte Simulation; Preisänderung wird ebenfalls ohne HTTP pausiert
    assert run_agent(db, agent, ctx).stats["created"] == 0
    p.deal.status = DS.PRICE_CHANGED
    db.commit()
    run = run_agent(db, agent, ctx)
    assert run.status == "ok" and run.stats["paused"] == 1
    assert db.query(CostEntry).filter_by(provider="pinterest_ads").count() == 0


def test_not_configured_without_account(db, ctx, clock, ads_env):
    make_pub(db, clock, "B000000001")
    api = FakeAdsApi()
    run = run_agent(db, PinterestAdsAgent(client=make_client(api, account="")), ctx)
    assert run.stats["created"] == 0 and "nicht konfiguriert" in run.stats["skipped"]
    assert api.calls == []


def test_config_defaults_are_safe(monkeypatch):
    for k in ("PINTEREST_ADS_DAILY_BUDGET_EUR", "PINTEREST_ADS_MONTHLY_BUDGET_EUR", "PINTEREST_ADS_AUTO_ACTIVATE",
              "PINTEREST_ADS_PER_AD_DAILY_EUR"):
        monkeypatch.delenv(k, raising=False)
    cfg = AdsConfig.from_env()
    assert cfg.daily_budget_eur == 0 and not cfg.enabled and cfg.auto_activate is False
    monkeypatch.setenv("PINTEREST_ADS_DAILY_BUDGET_EUR", "abc")
    assert AdsConfig.from_env().daily_budget_eur == 0
    monkeypatch.setenv("PINTEREST_ADS_DAILY_BUDGET_EUR", "5")
    monkeypatch.setenv("PINTEREST_ADS_PER_AD_DAILY_EUR", "50")
    assert AdsConfig.from_env().per_ad_daily_eur == 5  # nie über dem Tagesbudget
