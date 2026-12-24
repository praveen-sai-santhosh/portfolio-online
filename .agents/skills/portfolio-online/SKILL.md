---
name: portfolio-online
description: >-
  Builds a stylish, configuration-driven online portfolio web application tailored
  for Senior Software Engineer and AI Engineer roles, using Python or Java as the
  primary backend stack and configured for free deployment on open-source or
  free-tier hosting platforms. Use this skill when the user asks to create,
  scaffold, customize, or deploy a developer portfolio website from a code
  configuration file.
---

# Portfolio Online Builder

Create a production-quality, resume-ready online portfolio application where **all candidate data is driven by a single configuration file** (`config/portfolio.yaml` or `config/portfolio.json`), styled to impress hiring managers and engineering leaders for **Senior Software Engineer** and **AI Engineer** roles, and deployable for free.

## Guiding Principles

- **Config-driven content:** Never hardcode candidate details (name, bio, experience, projects, metrics, links, skills) inside HTML templates, Java classes, or Python modules. Every piece of content comes from `config/portfolio.yaml` (validated on startup with Pydantic in Python or Jackson/Bean Validation in Java).
- **Senior SWE & AI Engineer aesthetic:** Clean, editorial, high-contrast layout (default dark mode with light-mode toggle), crisp typography (`Inter` / `Geist` + `JetBrains Mono`), subtle motion, zero clutter, and quantified impact metrics (latency, throughput, scale, model evals, cost savings).
- **Free, zero-cost deployment:** Support at least one free hosting target out of the box with ready-to-use deployment files (`Dockerfile`, GitHub Actions workflow, or static build script).
- **Fast & accessible:** Semantic HTML, responsive mobile-first layout, keyboard-friendly navigation, OpenGraph/SEO metadata generated from config, and printable/downloadable resume support.

## Workflow

### 1. Gather Inputs & Confirm Stack

If the user has not already specified them, ask once or pick the sensible defaults below:

- **Primary stack:**
  - **Python (default):** FastAPI + Jinja2 + Tailwind CSS (CDN or built) + Pydantic config validation. Best balance of simplicity, AI-demo extensibility, and free hosting options.
  - **Java:** Spring Boot 3+ + Thymeleaf + Tailwind CSS + Jackson/YAML config binding (`@ConfigurationProperties`). Best when targeting Java/JVM Senior SWE roles.
- **Role emphasis:** `senior-swe`, `ai-engineer`, or `hybrid` (controls section ordering, hero positioning, and project card badges).
- **Free deployment target:**
  - **GitHub Pages (recommended for $0 always-on static):** Generate a static build script (`scripts/build_static.py` or Maven/Gradle profile) + `.github/workflows/deploy-pages.yml` so the site has zero cold starts and no server costs.
  - **Hugging Face Spaces (Docker SDK):** Great for AI Engineers who want a live FastAPI/Spring Boot server (e.g., interactive RAG/agent demos).
  - **Render / Koyeb (free web service):** Standard `Dockerfile` + health check endpoint (`/healthz`).

See [stacks-and-deployment.md](./references/stacks-and-deployment.md) for exact directory layouts, dependencies, and CI/CD configs.

### 2. Define the Candidate Configuration Schema

Create `config/portfolio.yaml` as the single source of truth using the schema in [config-schema.md](./references/config-schema.md). Include realistic, clearly marked placeholder data if the user hasn't supplied their own details yet, so the site renders beautifully on first run.

Required sections:
- `profile` (name, headline, role focus, location, availability, summary, avatar/initials, social links, resume URL)
- `highlights` (3–4 quantified impact metrics, e.g., `10M+ req/day`, `42% latency cut`, `8+ yrs experience`)
- `experience` (role, company, period, location, impact bullets, tech stack tags)
- `projects` (featured flagship projects with architecture/AI summary, problem → approach → measurable outcome, tags, live/repo/case-study links, optional Mermaid/architecture diagram image)
- `skills` (grouped taxonomy: e.g., Languages, Systems & Distributed Backend, AI/ML & LLM Engineering, Cloud & Infra, Observability)
- `education`, `publications_or_talks`, `certifications`, and `open_source` (optional sections hidden automatically when empty)
- `theme` (accent color, default color mode, font pairing, feature flags like `enable_static_export`, `show_architecture_badges`)

### 3. Implement Core Application & UI

Build the app with clean separation between config loading, routing, and presentation:

1. **Config Loader & Validation:**
   - Python: Pydantic v2 models loading `config/portfolio.yaml` via `pyyaml`, failing fast with clear errors on missing required fields.
   - Java: `@ConfigurationProperties` record/POJO bound from `config/portfolio.yaml` with `jakarta.validation` annotations.
2. **Endpoints / Pages:**
   - `GET /` — Primary single-page portfolio with smooth section navigation (`About`, `Experience`, `Projects`, `Skills`, `Writing/OSS`, `Contact`).
   - `GET /projects/{slug}` — Detailed case-study view (problem statement, architecture/pipeline breakdown, trade-offs, benchmarks/evals, links).
   - `GET /healthz` — Lightweight JSON health check (`{"status": "ok"}`) for containerized free hosts.
   - `GET /resume` (optional) — Clean print-optimized HTML resume view generated from the same config (works cleanly with browser "Save as PDF").
3. **Visual Polish Checklist:**
   - Sticky glassmorphic top bar with minimal navigation and dark/light theme toggle (persisted in `localStorage`).
   - Hero section: crisp positioning statement, role badge, primary CTAs (`View Projects`, `Download Resume`, `Contact`), and subtle grid/gradient accent (no distracting particle blobs).
   - Quantified metrics strip directly below the hero.
   - Experience timeline with concise, impact-first bullets and subtle tech chips.
   - Filterable/categorized project grid (e.g., `All`, `Distributed Systems`, `AI / LLM`, `Open Source`) using lightweight vanilla JS or HTMX—no heavy SPA build step required.
   - Copy-to-clipboard email button and direct social links in the Contact/Footer section.
   - Responsive across mobile (`375px`), tablet (`768px`), and desktop (`1280px+`).
   - SEO meta tags, OpenGraph tags, and favicon derived from `config/portfolio.yaml`.

### 4. Add Free Deployment & Developer Experience Files

Include:
- `README.md` with:
  - 3-step local quickstart (install, edit `config/portfolio.yaml`, run).
  - Step-by-step free deployment instructions for the chosen platform(s).
  - How to customize theme colors, add a new project, or switch role focus.
- `Dockerfile` (multi-stage, non-root user, small base image like `python:3.12-slim` or `eclipse-temurin:21-jre-alpine`).
- GitHub Actions workflow (`.github/workflows/deploy-pages.yml` for GitHub Pages static export, or CI build + test workflow for container hosts).
- `.gitignore` and `.env.example` (only if optional analytics/contact endpoints are configured).

### 5. Verify Before Delivering

Run these checks and report the results clearly:

1. **Config validation:** Load `config/portfolio.yaml` through the app's validator and confirm zero schema errors.
2. **Automated smoke test:** Run a test suite verifying:
   - `GET /` returns `200` and renders the candidate's name, headline, experience, and featured projects.
   - `GET /projects/{slug}` returns `200` for valid slugs and `404` for invalid slugs.
   - `GET /healthz` returns `200` with `{"status": "ok"}`.
   - Changing a value in a test config fixture updates the rendered output (proving zero hardcoding).
3. **Static export / build check:** If GitHub Pages static export is enabled, run the build script and confirm `dist/index.html` and assets are generated cleanly.
4. **Docker build check** (if Docker is available): Build the image or validate the `Dockerfile` configuration.
5. **Visual/responsive check:** Preview the running server locally (or inspect screenshots) on desktop and mobile widths to ensure typography, contrast, and spacing look sharp.

## Common Pitfalls to Avoid

- Hardcoding names, bios, or project arrays inside templates instead of `config/portfolio.yaml`.
- Adding a heavy React/Next.js/Node toolchain when Python or Java templates + Tailwind + minimal JS/HTMX keeps deployment and maintenance far simpler.
- Requiring paid databases or paid hosting services for static portfolio data.
- Shipping empty sections (e.g., an empty Publications section) instead of conditionally hiding them when the config list is empty.
- Forgetting `base_path` handling when deploying to GitHub Pages project URLs (`https://<user>.github.io/<repo>/`).
