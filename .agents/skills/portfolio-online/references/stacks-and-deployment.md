# Recommended Tech Stacks & Free Deployment Targets

Choose the stack that best aligns with the candidate's target role and preferred free hosting platform.

## Option A: Python Stack (Default — Best for AI Engineer & Hybrid Roles)

**Tech stack:** Python 3.12 · FastAPI · Jinja2 · Pydantic v2 · PyYAML · Tailwind CSS (CDN or standalone CLI) · pytest

```text
portfolio-online/
├── app/
│   ├── __init__.py
│   ├── main.py              # FastAPI routes (/, /projects/{slug}, /resume, /healthz)
│   ├── config_loader.py     # Pydantic v2 models + YAML loader
│   ├── templates/
│   │   ├── base.html
│   │   ├── index.html
│   │   ├── project_detail.html
│   │   └── resume.html
│   └── static/
│       ├── css/custom.css
│       ├── js/app.js        # Theme toggle, category filter, copy email
│       └── diagrams/
├── config/
│   └── portfolio.yaml       # Single source of truth for candidate data
├── scripts/
│   └── build_static.py      # Renders /, /projects/{slug}/, /resume/, and copies static/ to dist/
├── tests/
│   └── test_app.py          # Smoke tests + config-driven rendering assertions
├── .github/workflows/
│   └── deploy-pages.yml     # Free GitHub Pages CI/CD
├── Dockerfile
├── requirements.txt
└── README.md
```

### Dependencies (`requirements.txt`)
```text
fastapi>=0.115.0
uvicorn[standard]>=0.30.0
jinja2>=3.1.4
pydantic>=2.9.0
pyyaml>=6.0.2
httpx>=0.27.0
pytest>=8.3.0
```

### Static Export Pattern (`scripts/build_static.py`)
Use FastAPI's `TestClient` (or direct Jinja2 rendering) to render:
- `dist/index.html`
- `dist/projects/<slug>/index.html`
- `dist/resume/index.html`
- Copy `app/static/` → `dist/static/`
- Respect `meta.base_path` (passed via env var `PORTFOLIO_BASE_PATH` in GitHub Actions) for all asset and internal links.

---

## Option B: Java Stack (Best for Senior Java / JVM SWE Roles)

**Tech stack:** Java 21 · Spring Boot 3.x · Thymeleaf · Spring Validation · SnakeYAML / Jackson YAML · Tailwind CSS · JUnit 5

```text
portfolio-online/
├── src/main/java/dev/portfolio/
│   ├── PortfolioApplication.java
│   ├── config/PortfolioProperties.java   # @ConfigurationProperties + Jakarta Validation
│   └── web/PortfolioController.java      # /, /projects/{slug}, /resume, /healthz
├── src/main/resources/
│   ├── application.yml                   # Imports classpath or file:config/portfolio.yaml
│   ├── templates/
│   │   ├── base.html
│   │   ├── index.html
│   │   ├── project-detail.html
│   │   └── resume.html
│   └── static/
├── config/
│   └── portfolio.yaml                    # Mounted or packaged via spring.config.import
├── src/test/java/dev/portfolio/
│   └── PortfolioControllerTest.java
├── Dockerfile                            # Multi-stage Maven/Gradle build -> temurin:21-jre-alpine
├── pom.xml (or build.gradle)
└── README.md
```

Config binding note: load `config/portfolio.yaml` externally via `spring.config.import=optional:file:./config/portfolio.yaml,classpath:portfolio.yaml` so the candidate can update content without recompiling Java sources.

---

## Free Hosting Targets

| Platform | Best For | Cost | Cold Starts | Required Files |
| :--- | :--- | :--- | :--- | :--- |
| **GitHub Pages** | Python static export (or pre-rendered HTML) | $0 forever | None (CDN) | `scripts/build_static.py` + `.github/workflows/deploy-pages.yml` |
| **Hugging Face Spaces** | Live Python (FastAPI) or Java (Docker) servers, AI demos | $0 (CPU basic) | Sleep on idle | `Dockerfile` exposing port `7860`, Space README frontmatter (`sdk: docker`) |
| **Render** | Live FastAPI or Spring Boot web services | $0 free tier | Spins down after idle | `Dockerfile` + `/healthz` endpoint |
| **Koyeb** | Containerized Java / Python apps | $0 starter tier | Low | `Dockerfile` + `/healthz` endpoint |

### Minimal GitHub Pages Workflow (`.github/workflows/deploy-pages.yml`)
```yaml
name: Deploy Portfolio to GitHub Pages

on:
  push:
    branches: ["main"]
  workflow_dispatch:

permissions:
  contents: read
  pages: write
  id-token: write

concurrency:
  group: "pages"
  cancel-in-progress: true

jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.12"
      - run: pip install -r requirements.txt
      - run: python scripts/build_static.py
        env:
          PORTFOLIO_BASE_PATH: "/${{ github.event.repository.name }}"
      - uses: actions/upload-pages-artifact@v3
        with:
          path: dist

  deploy:
    environment:
      name: github-pages
      url: ${{ steps.deployment.outputs.page_url }}
    runs-on: ubuntu-latest
    needs: build
    steps:
      - id: deployment
        uses: actions/deploy-pages@v4
```

*(If deploying to a root user domain `username.github.io`, set `PORTFOLIO_BASE_PATH: ""`.)*

### Minimal Multi-Stage Python Dockerfile
```dockerfile
FROM python:3.12-slim AS runtime
WORKDIR /app
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 PORT=8000
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app ./app
COPY config ./config
RUN useradd -m appuser && chown -R appuser:appuser /app
USER appuser
EXPOSE 8000
CMD ["sh", "-c", "uvicorn app.main:app --host 0.0.0.0 --port ${PORT}"]
```
