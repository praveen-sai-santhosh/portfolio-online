from __future__ import annotations

import os
import re
from pathlib import Path
from typing import Literal

import yaml
from pydantic import BaseModel, Field, field_validator

SLUG_PATTERN = re.compile(r"^[a-z0-9-]+$")
BASE_PATH_ENV = "PORTFOLIO_BASE_PATH"
CONFIG_PATH_ENV = "PORTFOLIO_CONFIG_PATH"
DEFAULT_CONFIG_PATH = Path(__file__).resolve().parent.parent / "config" / "portfolio.yaml"


def _validate_url(value: str) -> str:
    if not value:
        return value
    if not (
        value.startswith("http://")
        or value.startswith("https://")
        or value.startswith("/")
    ):
        raise ValueError(f"URL must start with http://, https://, or /: {value!r}")
    return value


class MetaConfig(BaseModel):
    site_url: str = "https://example.com"
    base_path: str = ""
    seo_description: str = ""
    role_focus: Literal["senior-swe", "ai-engineer", "hybrid"] = "hybrid"

    @field_validator("site_url")
    @classmethod
    def check_site_url(cls, v: str) -> str:
        return _validate_url(v)

    @field_validator("base_path")
    @classmethod
    def check_base_path(cls, v: str) -> str:
        v = v.strip()
        if not v:
            return ""
        if not v.startswith("/"):
            raise ValueError("meta.base_path must start with '/' when non-empty")
        if v.endswith("/"):
            v = v.rstrip("/")
        return v


class ThemeConfig(BaseModel):
    default_mode: Literal["dark", "light"] = "dark"
    accent_color: str = "#6366f1"
    font_sans: str = "Inter"
    font_mono: str = "JetBrains Mono"
    show_architecture_badges: bool = True
    enable_resume_view: bool = True
    enable_static_export: bool = True


class SocialLinks(BaseModel):
    github: str = ""
    linkedin: str = ""
    scholar_or_blog: str = ""
    x: str = ""

    @field_validator("github", "linkedin", "scholar_or_blog", "x")
    @classmethod
    def check_social_url(cls, v: str) -> str:
        return _validate_url(v)


class ProfileConfig(BaseModel):
    name: str = Field(min_length=1)
    initials: str = ""
    headline: str = Field(min_length=1)
    subheadline: str = ""
    location: str = ""
    availability: str = ""
    avatar_url: str = ""
    email: str = Field(min_length=3)
    resume_url: str = "/resume"
    socials: SocialLinks = Field(default_factory=SocialLinks)

    @field_validator("avatar_url", "resume_url")
    @classmethod
    def check_profile_url(cls, v: str) -> str:
        return _validate_url(v)

    def resolved_initials(self) -> str:
        if self.initials:
            return self.initials.upper()[:3]
        parts = [p[0] for p in self.name.split() if p]
        return "".join(parts[:2]).upper() or "PF"


class HighlightItem(BaseModel):
    value: str = Field(min_length=1)
    label: str = Field(min_length=1)


class AboutConfig(BaseModel):
    paragraphs: list[str] = Field(default_factory=list)
    core_strengths: list[str] = Field(default_factory=list)


class ExperienceItem(BaseModel):
    company: str = Field(min_length=1)
    role: str = Field(min_length=1)
    period: str = Field(min_length=1)
    location: str = ""
    company_url: str = ""
    summary: str = ""
    achievements: list[str] = Field(default_factory=list)
    tech: list[str] = Field(default_factory=list)

    @field_validator("company_url")
    @classmethod
    def check_company_url(cls, v: str) -> str:
        return _validate_url(v)


class ProjectLinks(BaseModel):
    github: str = ""
    demo: str = ""
    writeup: str = ""

    @field_validator("github", "demo", "writeup")
    @classmethod
    def check_link_url(cls, v: str) -> str:
        return _validate_url(v)


class ProjectItem(BaseModel):
    slug: str = Field(min_length=1)
    title: str = Field(min_length=1)
    category: str = Field(min_length=1)
    featured: bool = False
    period: str = ""
    tagline: str = ""
    impact: str = ""
    problem: str = ""
    approach: list[str] = Field(default_factory=list)
    architecture_diagram: str = ""
    tech: list[str] = Field(default_factory=list)
    links: ProjectLinks = Field(default_factory=ProjectLinks)

    @field_validator("slug")
    @classmethod
    def check_slug(cls, v: str) -> str:
        if not SLUG_PATTERN.match(v):
            raise ValueError(
                f"Project slug {v!r} must contain only lowercase letters, digits, and hyphens"
            )
        return v

    @field_validator("architecture_diagram")
    @classmethod
    def check_diagram_url(cls, v: str) -> str:
        return _validate_url(v)


class SkillGroup(BaseModel):
    group: str = Field(min_length=1)
    items: list[str] = Field(default_factory=list)


class OpenSourceItem(BaseModel):
    name: str = Field(min_length=1)
    description: str = ""
    stars: str = ""
    url: str = ""

    @field_validator("url")
    @classmethod
    def check_url(cls, v: str) -> str:
        return _validate_url(v)


class PublicationItem(BaseModel):
    title: str = Field(min_length=1)
    venue: str = ""
    year: str = ""
    url: str = ""

    @field_validator("url")
    @classmethod
    def check_url(cls, v: str) -> str:
        return _validate_url(v)


class CertificationItem(BaseModel):
    name: str = Field(min_length=1)
    issuer: str = ""
    year: str = ""


class EducationItem(BaseModel):
    degree: str = Field(min_length=1)
    institution: str = Field(min_length=1)
    period: str = ""
    details: str = ""


class PortfolioConfig(BaseModel):
    meta: MetaConfig = Field(default_factory=MetaConfig)
    theme: ThemeConfig = Field(default_factory=ThemeConfig)
    profile: ProfileConfig
    highlights: list[HighlightItem] = Field(default_factory=list)
    about: AboutConfig = Field(default_factory=AboutConfig)
    experience: list[ExperienceItem] = Field(min_length=1)
    projects: list[ProjectItem] = Field(min_length=1)
    skills: list[SkillGroup] = Field(default_factory=list)
    open_source: list[OpenSourceItem] = Field(default_factory=list)
    publications: list[PublicationItem] = Field(default_factory=list)
    certifications: list[CertificationItem] = Field(default_factory=list)
    education: list[EducationItem] = Field(default_factory=list)

    @field_validator("projects")
    @classmethod
    def check_unique_slugs(cls, projects: list[ProjectItem]) -> list[ProjectItem]:
        seen: set[str] = set()
        for project in projects:
            if project.slug in seen:
                raise ValueError(f"Duplicate project slug found: {project.slug!r}")
            seen.add(project.slug)
        return projects

    def project_categories(self) -> list[str]:
        categories: list[str] = []
        for project in self.projects:
            if project.category not in categories:
                categories.append(project.category)
        return categories

    def get_project(self, slug: str) -> ProjectItem | None:
        for project in self.projects:
            if project.slug == slug:
                return project
        return None


def load_portfolio_config(config_path: Path | None = None) -> PortfolioConfig:
    """Load and validate portfolio configuration from YAML."""
    env_path = os.getenv(CONFIG_PATH_ENV)
    target_path = config_path or (Path(env_path) if env_path else DEFAULT_CONFIG_PATH)
    if not target_path.exists():
        raise FileNotFoundError(f"Portfolio config not found at {target_path}")

    with target_path.open("r", encoding="utf-8") as fh:
        raw_data = yaml.safe_load(fh) or {}

    config = PortfolioConfig.model_validate(raw_data)

    # Allow CI/deployment override for GitHub Pages project base paths.
    env_base_path = os.getenv(BASE_PATH_ENV)
    if env_base_path is not None:
        config.meta.base_path = MetaConfig.check_base_path(env_base_path)

    return config
