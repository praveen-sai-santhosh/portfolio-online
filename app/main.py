from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from app.config_loader import PortfolioConfig, load_portfolio_config

BASE_DIR = Path(__file__).resolve().parent
TEMPLATES_DIR = BASE_DIR / "templates"
STATIC_DIR = BASE_DIR / "static"


def _join_base_path(base_path: str, path: str) -> str:
    if not path:
        return base_path or "/"
    if path.startswith("http://") or path.startswith("https://") or path.startswith("mailto:") or path.startswith("#"):
        return path
    normalized = path if path.startswith("/") else f"/{path}"
    if not base_path:
        return normalized
    if normalized == "/":
        return f"{base_path}/"
    return f"{base_path}{normalized}"


def create_app(config_path: Path | None = None) -> FastAPI:
    config: PortfolioConfig = load_portfolio_config(config_path)

    app = FastAPI(
        title=f"{config.profile.name} — Portfolio",
        description=config.meta.seo_description,
        docs_url=None,
        redoc_url=None,
    )

    app.state.config = config
    app.mount("/static", StaticFiles(directory=str(STATIC_DIR)), name="static")

    templates = Jinja2Templates(directory=str(TEMPLATES_DIR))
    templates.env.globals["url_for_base"] = lambda p: _join_base_path(config.meta.base_path, p)

    role_labels = {
        "senior-swe": "Senior Software Engineer",
        "ai-engineer": "AI Engineer",
        "hybrid": "Senior SWE · AI Engineer",
    }

    def base_context(request: Request) -> dict:
        return {
            "request": request,
            "cfg": config,
            "role_badge": role_labels.get(config.meta.role_focus, "Senior Software Engineer"),
            "categories": config.project_categories(),
            "base_path": config.meta.base_path,
        }

    @app.get("/", response_class=HTMLResponse)
    async def index(request: Request) -> HTMLResponse:
        return templates.TemplateResponse(request, "index.html", base_context(request))

    @app.get("/projects/{slug}", response_class=HTMLResponse)
    async def project_detail(request: Request, slug: str) -> HTMLResponse:
        project = config.get_project(slug)
        if project is None:
            raise HTTPException(status_code=404, detail=f"Project '{slug}' not found")
        ctx = base_context(request)
        ctx["project"] = project
        ctx["related_projects"] = [p for p in config.projects if p.slug != slug][:2]
        return templates.TemplateResponse(request, "project_detail.html", ctx)

    @app.get("/resume", response_class=HTMLResponse)
    async def resume(request: Request) -> HTMLResponse:
        if not config.theme.enable_resume_view:
            raise HTTPException(status_code=404, detail="Resume view is disabled")
        return templates.TemplateResponse(request, "resume.html", base_context(request))

    @app.get("/healthz", response_class=JSONResponse)
    async def healthz() -> dict[str, str]:
        return {"status": "ok"}

    return app


app = create_app()
