from __future__ import annotations

import html
from pathlib import Path

import yaml
from fastapi.testclient import TestClient

from app.config_loader import load_portfolio_config
from app.main import create_app


def test_default_config_is_valid() -> None:
    cfg = load_portfolio_config()
    assert cfg.profile.name
    assert len(cfg.experience) >= 1
    assert len(cfg.projects) >= 1


def test_home_route_renders_candidate_data() -> None:
    app = create_app()
    cfg = app.state.config
    client = TestClient(app)

    resp = client.get("/")
    assert resp.status_code == 200
    assert cfg.profile.name in resp.text
    assert html.escape(cfg.profile.headline) in resp.text
    assert html.escape(cfg.experience[0].company) in resp.text
    assert html.escape(cfg.projects[0].title) in resp.text


def test_project_detail_and_404() -> None:
    app = create_app()
    cfg = app.state.config
    client = TestClient(app)

    slug = cfg.projects[0].slug
    ok = client.get(f"/projects/{slug}")
    assert ok.status_code == 200
    assert html.escape(cfg.projects[0].title) in ok.text
    assert html.escape(cfg.projects[0].problem) in ok.text

    missing = client.get("/projects/does-not-exist")
    assert missing.status_code == 404


def test_resume_and_healthz() -> None:
    app = create_app()
    client = TestClient(app)

    health = client.get("/healthz")
    assert health.status_code == 200
    assert health.json() == {"status": "ok"}

    resume = client.get("/resume")
    assert resume.status_code == 200
    assert "Print / Save as PDF" in resume.text


def test_custom_config_overrides_rendered_output(tmp_path: Path, monkeypatch) -> None:
    custom = {
        "meta": {"role_focus": "ai-engineer", "base_path": "/my-portfolio"},
        "theme": {"default_mode": "light", "accent_color": "#10b981"},
        "profile": {
            "name": "Priya Nair",
            "headline": "Principal AI Engineer",
            "email": "priya@example.org",
        },
        "experience": [
            {
                "company": "Helios Labs",
                "role": "Staff AI Engineer",
                "period": "2022 — Present",
            }
        ],
        "projects": [
            {
                "slug": "voice-agent-core",
                "title": "Low-Latency Voice Agent Core",
                "category": "AI / LLM",
                "tagline": "Sub-400ms streaming turn detection.",
            }
        ],
    }
    cfg_file = tmp_path / "portfolio.yaml"
    cfg_file.write_text(yaml.safe_dump(custom), encoding="utf-8")
    monkeypatch.delenv("PORTFOLIO_BASE_PATH", raising=False)

    app = create_app(config_path=cfg_file)
    client = TestClient(app)

    resp = client.get("/")
    assert resp.status_code == 200
    assert "Priya Nair" in resp.text
    assert "Principal AI Engineer" in resp.text
    assert "Helios Labs" in resp.text
    assert "/my-portfolio/static/css/custom.css" in resp.text
    assert "/my-portfolio/projects/voice-agent-core" in resp.text
    # Empty optional sections must stay hidden
    assert "Selected Publications" not in resp.text
    assert "Libraries &amp; Tools" not in resp.text
