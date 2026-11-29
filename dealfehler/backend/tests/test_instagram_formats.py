"""Instagram Reels & Story Agent."""
import shutil
from pathlib import Path

import pytest
from sqlalchemy import select

from app.agents.base import run_agent
from app.agents.instagram_formats import HTTPS_WARNING, InstagramFormatsAgent
from app.agents.master import run_cycle
from app.agents.publishing import PublisherAgent
from app.config import get_settings
from app.models import AgentState, ComplianceCheck, Deal, ErrorLog, MediaAsset, PlatformState, Publication
from app.models import PublicationStatus as PS

needs_ffmpeg = pytest.mark.skipif(not shutil.which("ffmpeg"), reason="ffmpeg nicht installiert")


@pytest.fixture
def https_media(monkeypatch):
    """Medien-URLs wie bei S3/CDN öffentlich per https erreichbar."""
    monkeypatch.setattr(get_settings(), "api_base_url", "https://api.dealfehler.test")


def _prepare(db, ctx, source, clock):
    source.add("B0AAAAAAA1", "Noise-Cancelling Kopfhörer Over-Ear", 10000, 2000)
    db.get(PlatformState, "instagram").enabled = True
    # Im Master-Zyklus läuft der Agent automatisch mit – hier zunächst pausieren, um ihn gezielt zu testen
    db.add(AgentState(name="instagram_formats", enabled=False))
    db.commit()
    run_cycle(db, ctx)
    clock.advance(minutes=11)
    run_cycle(db, ctx)
    db.get(AgentState, "instagram_formats").enabled = True
    db.commit()
    d = db.scalar(select(Deal).where(Deal.slug.like("noise%")))
    assert d.status.value == "geplant" and d.score >= 80
    return d


def _ig(db, fmt=None):
    q = select(Publication).where(Publication.platform == "instagram")
    if fmt:
        q = q.where(Publication.format == fmt)
    return db.scalars(q.order_by(Publication.id)).all()


@needs_ffmpeg
def test_story_and_reel_created_and_scheduled(db, ctx, source, clock, https_media):
    d = _prepare(db, ctx, source, clock)
    run = run_agent(db, InstagramFormatsAgent(seed=1), ctx)
    assert run.status == "ok", run.error
    assert run.stats["created"] == 2 and run.stats["scheduled"] == 2
    story, reel = _ig(db, "story")[0], _ig(db, "reel")[0]
    post = _ig(db, "post")[0]
    for p in (story, reel):
        assert p.status == PS.SCHEDULED and p.scheduled_at is not None
        assert p.caption.startswith("Anzeige") and "Stand" in p.caption
        assert p.media.license == "generated" and p.media.price_cents_rendered == d.current_price_cents
        assert db.scalar(select(ComplianceCheck).where(ComplianceCheck.publication_id == p.id,
                                                       ComplianceCheck.passed.is_(True)))
    assert story.media.kind == "story" and reel.media.kind == "reel"
    assert "Link in Bio" in reel.caption
    # Slots respektieren den Mindestabstand zum Post
    times = sorted([post.scheduled_at, story.scheduled_at, reel.scheduled_at])
    assert all((b - a).total_seconds() >= 120 * 60 for a, b in zip(times, times[1:], strict=False))
    data = (Path(get_settings().media_dir) / reel.media.storage_key).read_bytes()
    assert data[4:8] == b"ftyp"
    assert reel.media.public_url.startswith("https://")


@needs_ffmpeg
def test_no_duplicates_on_second_run(db, ctx, source, clock, https_media):
    _prepare(db, ctx, source, clock)
    run_agent(db, InstagramFormatsAgent(), ctx)
    run2 = run_agent(db, InstagramFormatsAgent(), ctx)
    assert run2.stats["created"] == 0 and run2.stats["scheduled"] == 0
    assert len(_ig(db, "story")) == 1 and len(_ig(db, "reel")) == 1
    assert len(db.scalars(select(MediaAsset).where(MediaAsset.kind == "reel")).all()) == 1


def test_low_score_creates_nothing(db, ctx, source, clock, https_media):
    d = _prepare(db, ctx, source, clock)
    d.score = 79
    db.commit()
    run = run_agent(db, InstagramFormatsAgent(), ctx)
    assert run.stats["skipped_score"] == 1
    assert _ig(db, "story") == [] and _ig(db, "reel") == []


@needs_ffmpeg
def test_daily_limit_respected(db, ctx, source, clock, https_media):
    _prepare(db, ctx, source, clock)
    db.get(PlatformState, "instagram").daily_limit = 2  # Post + 1 weiterer Beitrag
    db.commit()
    run = run_agent(db, InstagramFormatsAgent(), ctx)
    assert run.stats["scheduled"] == 1 and run.stats["capacity_full"] == 1
    assert _ig(db, "story")[0].status == PS.SCHEDULED
    assert _ig(db, "reel")[0].status == PS.DRAFT
    assert len([p for p in _ig(db) if p.status == PS.SCHEDULED]) == 2


def test_separate_story_quota(db, ctx, source, clock, https_media, monkeypatch):
    monkeypatch.setenv("INSTAGRAM_STORIES_SEPARATE_QUOTA", "true")
    monkeypatch.setenv("INSTAGRAM_STORIES_PER_DAY", "1")
    monkeypatch.setenv("INSTAGRAM_REELS_ENABLED", "false")
    _prepare(db, ctx, source, clock)
    db.get(PlatformState, "instagram").daily_limit = 1  # Post füllt das Feed-Limit
    db.commit()
    run = run_agent(db, InstagramFormatsAgent(), ctx)
    assert run.stats["scheduled"] == 1
    assert _ig(db, "story")[0].status == PS.SCHEDULED and _ig(db, "reel") == []


def test_without_https_nothing_planned_and_warning_once(db, ctx, source, clock):
    _prepare(db, ctx, source, clock)
    assert not get_settings().dry_run
    run = run_agent(db, InstagramFormatsAgent(), ctx)
    assert run.stats["skipped_no_https"] == 1 and run.stats["created"] == 0
    warnings = db.scalars(select(ErrorLog).where(ErrorLog.message == HTTPS_WARNING)).all()
    assert len(warnings) == 1 and warnings[0].level == "warning"


def test_dry_run_plans_without_https(db, ctx, source, clock, monkeypatch):
    monkeypatch.setenv("INSTAGRAM_REELS_ENABLED", "false")
    _prepare(db, ctx, source, clock)
    monkeypatch.setattr(get_settings(), "dry_run", True)
    run = run_agent(db, InstagramFormatsAgent(), ctx)
    assert run.stats["scheduled"] == 1 and _ig(db, "story")[0].status == PS.SCHEDULED


@needs_ffmpeg
def test_publisher_sends_story_and_reel(db, ctx, source, clock, publishers, https_media):
    _prepare(db, ctx, source, clock)
    run_agent(db, InstagramFormatsAgent(), ctx)
    for _ in range(4):
        run_agent(db, PublisherAgent(), ctx)
        clock.advance(minutes=121)
    reqs = publishers["instagram"].requests
    assert [r.format for r in reqs] == ["post", "story", "reel"]
    by_fmt = {r.format: r for r in reqs}
    assert by_fmt["reel"].media_url.endswith(".mp4") and by_fmt["reel"].media_url.startswith("https://")
    assert by_fmt["story"].media_url.endswith(".png")
    assert all(p.status == PS.PUBLISHED for p in _ig(db)), [(p.format, p.status, p.last_error) for p in _ig(db)]
