import io
import re
from datetime import timedelta

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import select

from app.agents.base import AgentContext, run_agent
from app.agents.master import run_cycle
from app.agents.publishing import PublisherAgent
from app.api import linkhub
from app.config import get_settings
from app.domain.timeutil import now
from app.main import create_app
from app.models import Deal, PricePoint, Publication, Role, User
from app.models import DealStatus as S
from app.models import PublicationStatus as PS
from app.security import hash_password


@pytest.fixture
def api(db):
    for email, role in [("editor@df.de", Role.EDITOR), ("viewer@df.de", Role.VIEWER)]:
        db.add(User(email=email, password_hash=hash_password("passwort1234"), role=role))
    db.commit()
    app = create_app()
    # Bis zur Registrierung in app.main hier einhängen (idempotent)
    paths = {getattr(r, "path", "") for r in app.routes}
    if "/api/whatsapp/digest" not in paths:
        app.include_router(linkhub.public_router)
        app.include_router(linkhub.router)
    with TestClient(app) as c:
        yield c


def tok(api, email):
    r = api.post("/api/auth/login", json={"email": email, "password": "passwort1234"})
    assert r.status_code == 200
    return {"Authorization": f"Bearer {r.json()['access_token']}"}


def _published_deal(api, db, clock, publishers, asin="B0LINK0001", title="Akku-Bohrschrauber 18 V") -> Deal:
    e = tok(api, "editor@df.de")
    csv_text = f"asin,title,price,url,category\n{asin},{title},49.99,https://www.amazon.de/dp/{asin},Werkzeug\n"
    r = api.post("/api/products/import", files={"file": ("f.csv", io.BytesIO(csv_text.encode()), "text/csv")}, headers=e)
    assert r.json()["deals_created"] == 1
    deal = db.scalar(select(Deal).join(Deal.product).where(Deal.product.has(external_id=asin)))
    for d in range(4, 40, 3):
        db.add(PricePoint(product_id=deal.product_id, price_cents=9999, source="feed",
                          observed_at=clock() - timedelta(days=d)))
    db.commit()
    ctx = AgentContext(sources={}, publisher_factory=lambda p: publishers[p], clock=clock)
    run_cycle(db, ctx)
    assert api.post(f"/api/deals/{deal.id}/confirm-price", json={"price": "49,99"}, headers=e).json()["outcome"] == "verified"
    clock.t = now()
    run_cycle(db, ctx)
    run_agent(db, PublisherAgent(), ctx)
    web = db.scalar(select(Publication).where(Publication.platform == "website", Publication.deal_id == deal.id))
    assert web.status == PS.PUBLISHED, web.last_error
    db.refresh(deal)
    return deal


def test_links_endpoint_has_no_secrets(api, monkeypatch):
    s = get_settings()
    monkeypatch.setattr(s, "whatsapp_channel_invite_url", "https://whatsapp.com/channel/ABC123")
    monkeypatch.setattr(s, "telegram_channel_id", "@dealfehler")
    monkeypatch.setattr(s, "telegram_bot_token", "123456:GEHEIM-bot-token")
    r = api.get("/api/public/links")
    assert r.status_code == 200
    body = r.json()
    assert body["whatsapp_channel_url"] == "https://whatsapp.com/channel/ABC123"
    assert body["telegram_channel_url"] == "https://t.me/dealfehler"
    raw = r.text
    for secret in ("GEHEIM", s.secret_key, "token"):
        assert secret not in raw
    # Numerische Kanal-ID ist kein teilbarer Link
    monkeypatch.setattr(s, "telegram_channel_id", "-1001234567890")
    monkeypatch.setattr(s, "whatsapp_channel_invite_url", None)
    body = api.get("/api/public/links").json()
    assert body["telegram_channel_url"] is None and body["whatsapp_channel_url"] is None


def test_digest_requires_login(api):
    assert api.get("/api/whatsapp/digest").status_code == 401


def test_digest_content_and_only_active(api, db, clock, publishers):
    deal = _published_deal(api, db, clock, publishers)
    v = tok(api, "viewer@df.de")
    d = api.get("/api/whatsapp/digest", headers=v).json()
    assert d["count"] == 1
    text = d["text"]
    assert text.startswith("Anzeige")
    assert "Als Amazon-Partner verdiene ich an qualifizierten Verkäufen" in text.splitlines()[-1]
    assert re.search(r"Preis Stand: \d{2}\.\d{2}\.\d{4}, \d{2}:\d{2} Uhr", text)
    assert f"/deals/{deal.slug}?src=whatsapp" in text
    assert "49,99 €" in text
    assert "amazon.de" not in text  # verlinkt auf die eigene Deal-Seite, nicht direkt auf Amazon

    # Abgelaufene Deals erscheinen nicht mehr
    deal.status = S.EXPIRED
    db.commit()
    d = api.get("/api/whatsapp/digest", headers=v).json()
    assert d["count"] == 0 and deal.slug not in d["text"]
    assert d["text"].startswith("Anzeige")


def test_publication_image_proxy(api, db, clock, publishers):
    _published_deal(api, db, clock, publishers)
    v = tok(api, "viewer@df.de")
    pub = db.scalar(select(Publication).where(Publication.media_id.is_not(None)))
    if pub is None:
        pytest.skip("kein Beitrag mit Bild erzeugt")
    r = api.get(f"/api/whatsapp/publications/{pub.id}/image", headers=v)
    assert r.status_code == 200 and r.headers["content-type"].startswith("image/")
    assert api.get(f"/api/whatsapp/publications/{pub.id}/image").status_code == 401
    assert api.get("/api/whatsapp/publications/999999/image", headers=v).status_code == 404
