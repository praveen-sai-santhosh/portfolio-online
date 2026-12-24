# Portfolio Configuration Schema (`config/portfolio.yaml`)

All candidate details live in a single YAML file. Empty optional lists (`publications`, `certifications`, `open_source`) automatically hide their corresponding UI sections.

```yaml
meta:
  site_url: "https://username.github.io/portfolio"
  base_path: "" # Set to "/<repo-name>" for GitHub Pages project sites
  seo_description: "Senior Software Engineer & AI Engineer specializing in distributed systems and production LLM platforms."
  role_focus: "hybrid" # One of: senior-swe | ai-engineer | hybrid

theme:
  default_mode: "dark" # dark | light
  accent_color: "#6366f1" # Indigo; e.g. #10b981 (emerald), #0ea5e9 (sky), #8b5cf6 (violet)
  font_sans: "Inter"
  font_mono: "JetBrains Mono"
  show_architecture_badges: true
  enable_resume_view: true
  enable_static_export: true

profile:
  name: "Your Full Name"
  initials: "YN"
  headline: "Senior Software Engineer & AI Systems Architect"
  subheadline: "Building reliable distributed systems and production LLM pipelines at scale."
  location: "City, Country (Open to Remote)"
  availability: "Open to Senior / Staff opportunities"
  avatar_url: "" # Optional path like "/static/avatar.jpg"; falls back to initials badge
  email: "you@example.com"
  resume_url: "/resume" # Or direct link to PDF in /static/resume.pdf
  socials:
    github: "https://github.com/yourusername"
    linkedin: "https://linkedin.com/in/yourusername"
    scholar_or_blog: ""
    x: ""

highlights:
  - value: "8+"
    label: "Years building production systems"
  - value: "10M+"
    label: "Daily requests handled"
  - value: "42%"
    label: "P99 latency reduction"
  - value: "3x"
    label: "AI eval quality lift"

about:
  paragraphs:
    - "Short, crisp summary emphasizing systems thinking, ownership, and measurable business outcomes."
    - "Second paragraph highlighting AI/ML engineering depth, architectural rigor, and cross-functional leadership."
  core_strengths:
    - "Distributed Systems & High-Throughput APIs"
    - "RAG, Agentic Workflows & LLM Evaluation"
    - "Cloud-Native Reliability & Observability"

experience:
  - company: "Company Name"
    role: "Senior Software Engineer / AI Engineer"
    period: "2023 — Present"
    location: "Remote / City"
    company_url: "https://example.com"
    summary: "Led architecture and delivery of core platform and AI capabilities."
    achievements:
      - "Designed and scaled a multi-tenant inference gateway handling 5k RPS at sub-120ms P99 overhead."
      - "Built an automated RAG evaluation harness cutting hallucinations by 35% before production deploys."
      - "Mentored 6 engineers and standardized RFC/design-review practices across platform teams."
    tech: ["Python", "FastAPI", "Java", "Kafka", "Kubernetes", "PostgreSQL", "PyTorch"]

projects:
  - slug: "distributed-rag-platform"
    title: "Production RAG & Evaluation Platform"
    category: "AI / LLM" # Used for category filter tabs
    featured: true
    period: "2025"
    tagline: "Hybrid retrieval, semantic caching, and automated hallucination scoring."
    impact: "35% higher answer faithfulness · 52% lower token cost"
    problem: "Enterprise Q&A suffered from stale answers, high latency, and unmeasured regressions."
    approach:
      - "Combined BM25 + dense vector search with reciprocal rank fusion and cross-encoder reranking."
      - "Added Redis semantic cache and streaming SSE responses."
      - "Integrated CI evaluation suite tracking faithfulness, recall@k, and latency."
    architecture_diagram: "" # Optional path to image/SVG under /static/diagrams/
    tech: ["Python", "FastAPI", "pgvector", "Redis", "OpenTelemetry", "Docker"]
    links:
      github: "https://github.com/yourusername/rag-platform"
      demo: ""
      writeup: ""

  - slug: "event-driven-ledger"
    title: "High-Throughput Event-Driven Ledger"
    category: "Distributed Systems"
    featured: true
    period: "2024"
    tagline: "Idempotent double-entry processing engine built for horizontal scale."
    impact: "15k TPS sustained · 99.995% uptime"
    problem: "Batch settlement introduced reconciliation lag and single points of failure."
    approach:
      - "Implemented partitioned Kafka consumers with transactional outbox and idempotency keys."
      - "Added Prometheus metrics, structured tracing, and automated chaos testing."
    architecture_diagram: ""
    tech: ["Java", "Spring Boot", "Kafka", "PostgreSQL", "Kubernetes"]
    links:
      github: "https://github.com/yourusername/event-ledger"
      demo: ""
      writeup: ""

skills:
  - group: "Languages"
    items: ["Python", "Java", "SQL", "TypeScript", "Bash"]
  - group: "AI & ML Engineering"
    items: ["LLMs & Prompt Engineering", "RAG Pipelines", "Agentic Workflows", "Eval Harnesses", "PyTorch", "Vector DBs"]
  - group: "Backend & Distributed Systems"
    items: ["FastAPI", "Spring Boot", "Kafka", "gRPC", "Redis", "PostgreSQL", "Event-Driven Architecture"]
  - group: "Cloud & Infrastructure"
    items: ["Docker", "Kubernetes", "AWS / GCP", "Terraform", "GitHub Actions", "OpenTelemetry"]

open_source: []
publications: []
certifications: []

education:
  - degree: "B.S. in Computer Science"
    institution: "University Name"
    period: "2014 — 2018"
    details: ""
```

## Validation Rules

- `profile.name`, `profile.headline`, `profile.email`, `experience`, and `projects` must be present and non-empty.
- Each project `slug` must be unique, lowercase, and hyphenated (`^[a-z0-9-]+$`).
- All URLs (when non-empty) must start with `http://`, `https://`, or `/`.
- `meta.base_path` must either be `""` or start with `/` and NOT end with `/`.
