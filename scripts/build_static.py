"""Export the FastAPI portfolio into a static site inside dist/ for free hosting (e.g., GitHub Pages)."""
from __future__ import annotations

import shutil
import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT_DIR))

from fastapi.testclient import TestClient  # noqa: E402

from app.main import STATIC_DIR, create_app  # noqa: E402

DIST_DIR = ROOT_DIR / "dist"


def build_static() -> None:
    if DIST_DIR.exists():
        shutil.rmtree(DIST_DIR)
    DIST_DIR.mkdir(parents=True, exist_ok=True)

    app = create_app()
    cfg = app.state.config
    client = TestClient(app)

    # 1. Home page
    home = client.get("/")
    home.raise_for_status()
    (DIST_DIR / "index.html").write_text(home.text, encoding="utf-8")

    # 2. Project detail pages
    for project in cfg.projects:
        resp = client.get(f"/projects/{project.slug}")
        resp.raise_for_status()
        out_dir = DIST_DIR / "projects" / project.slug
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / "index.html").write_text(resp.text, encoding="utf-8")

    # 3. Resume page
    if cfg.theme.enable_resume_view:
        resume_resp = client.get("/resume")
        resume_resp.raise_for_status()
        resume_dir = DIST_DIR / "resume"
        resume_dir.mkdir(parents=True, exist_ok=True)
        (resume_dir / "index.html").write_text(resume_resp.text, encoding="utf-8")

    # 4. Copy static assets
    shutil.copytree(STATIC_DIR, DIST_DIR / "static")

    # 5. Disable Jekyll processing on GitHub Pages
    (DIST_DIR / ".nojekyll").write_text("", encoding="utf-8")

    print(f"Static portfolio built successfully in {DIST_DIR}")
    print(f"Pages generated: index.html, {len(cfg.projects)} project case studies" + (", resume/index.html" if cfg.theme.enable_resume_view else ""))


if __name__ == "__main__":
    build_static()
