# Portfolio Online (Python · FastAPI · Config-Driven)

A stylish, zero-cost, configuration-driven online portfolio designed for **Senior Software Engineer** and **AI Engineer** roles.

All candidate details—bio, metrics, experience, projects, skills, open-source repos, writing, education, and theme—live inside a single validated YAML file: [`config/portfolio.yaml`](config/portfolio.yaml).

## Quickstart (3 Steps)

1. **Install dependencies**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   ```

2. **Add your details**
   Edit `config/portfolio.yaml` with your name, headline, experience, projects, skills, and links. Invalid fields fail fast on startup via Pydantic v2.

3. **Run locally**
   ```bash
   uvicorn app.main:app --reload
   ```
   Open <http://127.0.0.1:8000> (and <http://127.0.0.1:8000/resume> for the print-ready PDF resume view).

## Features

- **100% config-driven:** Zero personal data hardcoded in templates.
- **Dark & light mode:** Default dark editorial theme with persisted toggle.
- **Role-ready layout:** Quantified impact strip, experience timeline, filterable project grid (`AI / LLM`, `Distributed Systems`, `Open Source`), and detailed `/projects/{slug}` case studies.
- **Print-ready resume:** `/resume` renders an ATS-friendly printable page from the same YAML config.
- **Automatic section hiding:** Empty optional lists (`open_source`, `publications`, `certifications`, `education`) are hidden automatically.
- **Free deployment:** Export to static HTML for **GitHub Pages** (`$0`, zero cold starts) or deploy the `Dockerfile` on **Hugging Face Spaces**, **Render**, or **Koyeb**.

## Free Deployment

### Option 1: GitHub Pages (Recommended — $0, Zero Cold Starts)
1. Push this repository to GitHub (default branch: `main`).
2. In GitHub **Settings → Pages**, set **Source** to **GitHub Actions**.
3. The included workflow `.github/workflows/deploy-pages.yml` automatically runs tests, exports `dist/`, and publishes the site.
   - Deploying to a **project repo** (`https://<user>.github.io/<repo>/`)? Leave `PORTFOLIO_BASE_PATH: "/${{ github.event.repository.name }}"` as-is.
   - Deploying to a **user root site** (`https://<user>.github.io/`)? Change it to `PORTFOLIO_BASE_PATH: ""`.

To preview the static export locally:
```bash
python scripts/build_static.py
```

### Option 2: Docker (Hugging Face Spaces / Render / Koyeb)
```bash
docker build -t portfolio-online .
docker run -p 8000:8000 portfolio-online
```
Health check endpoint: `GET /healthz` → `{"status": "ok"}`.

## Testing

```bash
pytest -q
```
