# Architecture Diagram — TaskTrack

## Diagram Files

- `architecture_diagram.puml` — PlantUML source
- Render at [plantuml.com](https://www.plantuml.com/plantuml/uml/) or with PlantUML CLI

## Architecture Overview

TaskTrack uses a **three-layer architecture** deployed locally on a single machine:

```
┌─────────────────────────────────────────────────────┐
│                 Browser (Client)                     │
│  ┌──────────────┐ ┌───────────┐ ┌────────────────┐  │
│  │ HTML Pages   │ │ CSS       │ │ JavaScript     │  │
│  │ (Jinja2)     │ │ (style.css)│ │ (app.js)       │  │
│  └──────────────┘ └───────────┘ └────────────────┘  │
└──────────────────────┬──────────────────────────────┘
                       │ HTTP (JSON + HTML)
┌──────────────────────▼──────────────────────────────┐
│            FastAPI Application (Server)               │
│  ┌──────────────┐ ┌───────────┐ ┌────────────────┐  │
│  │ Routes       │ │ Pydantic  │ │ CRUD Functions │  │
│  │ (main.py)    │→│ Validation│→│ (crud.py)      │  │
│  └──────────────┘ │ (schemas) │ └───────┬────────┘  │
│                    └───────────┘         │            │
│  ┌──────────────────────────────────────┐│           │
│  │ SQLAlchemy Models (models.py)        ││           │
│  └──────────────────────────────────┬───┘│           │
└─────────────────────────────────────┼────┘           │
                                      │                 │
┌─────────────────────────────────────▼────────────────┐
│                   Data Layer                          │
│  ┌────────────────────────────────────────────────┐  │
│  │ SQLite (tasktrack.db)                          │  │
│  │ Table: assignments                             │  │
│  └────────────────────────────────────────────────┘  │
└──────────────────────────────────────────────────────┘
```

## Component Descriptions

### 1. Browser (Client Layer)

| Component | Technology | Purpose |
|---|---|---|
| HTML Pages | Jinja2 templates (server-rendered) | Structure and content of all pages (home, new, edit) |
| CSS | style.css (CSS custom properties) | Styling, layout, responsive design, dark mode (prefers-color-scheme), accessibility (AA contrast, focus states) |
| JavaScript | app.js (vanilla JS) | Client-side validation, form submission via Fetch API, `<dialog>` delete confirmation, in-place status toggle, toast notifications, relative due dates, search, sort, subject filter |

### 2. FastAPI Application (Server Layer)

| Component | Technology | Purpose |
|---|---|---|
| Routes & Template Rendering | FastAPI + Jinja2Templates (`main.py`) | HTTP endpoint handlers, template rendering, error handling, `/health` readiness probe |
| Pydantic Validation | Pydantic v2 (`schemas.py`) | Request body validation — field types, lengths, whitespace stripping, status pattern, distant-past date rejection |
| CRUD Operations | Python functions (`crud.py`) | Business logic — create, read, update, delete, toggle status, compute overdue, search, subject filter, sort |
| SQLAlchemy Models | SQLAlchemy 2.x ORM (`models.py`) | Database table mapping, CHECK constraint on status |

### 3. Data Layer

| Component | Technology | Purpose |
|---|---|---|
| SQLite Database | SQLite 3 (`tasktrack.db`) | Persistent storage of all assignment records in a single file |

## Technology Justification

| Technology | Why Chosen |
|---|---|
| **FastAPI** | Modern Python web framework with built-in validation (Pydantic), auto-generated API docs, async support, and type hints. Lightweight enough for a small project. |
| **Pydantic** | Integrated with FastAPI for request validation. Declarative field constraints reduce boilerplate validation code. |
| **SQLAlchemy** | Industry-standard Python ORM. Generates parameterised SQL queries automatically, preventing SQL injection. Supports migration to other databases if needed. |
| **SQLite** | Zero-configuration, file-based database. No server process needed. Ideal for single-user local deployment. |
| **Jinja2** | Server-side templating integrated with FastAPI/Starlette. Automatic HTML escaping prevents XSS. |
| **Vanilla JavaScript** | No framework dependency. Sufficient for form handling, fetch requests, `<dialog>` confirmations, toast UI, and client-side search/sort. |
| **Uvicorn** | ASGI server for FastAPI. Supports hot reload during development. |

## Deployment

- **Environment:** Local machine (macOS, Windows, or Linux)
- **Server:** Uvicorn running on `http://127.0.0.1:8000`
- **Database:** `tasktrack.db` file in the project root directory
- **No external services:** No cloud, no external APIs, no authentication server
- **CI:** GitHub Actions runs pytest and ruff on push/PR to `main` and `phases` branches
- **Seed data:** `scripts/seed.py` populates 12 realistic sample assignments for demos (idempotent; skips if data already exists)

## Scalability Limits and Bottlenecks

| Limitation | Description | Impact |
|---|---|---|
| **Single-user only** | No authentication or session management. All data belongs to one implicit user. | Cannot support multiple students simultaneously. |
| **SQLite single-writer** | SQLite supports only one write operation at a time. | Not suitable for concurrent multi-user access. |
| **Local deployment** | Runs on localhost only. | Not accessible from other machines without additional configuration. |
| **No caching** | Every page load queries the database. | Acceptable for a small dataset (<100 assignments); would need caching for thousands. |
| **Synchronous endpoints** | CRUD operations use synchronous SQLAlchemy sessions. | Acceptable for local use; async sessions would be needed for high concurrency. |

## Security Measures

| Measure | Implementation |
|---|---|
| SQL injection prevention | SQLAlchemy ORM generates parameterised queries; no raw SQL |
| XSS prevention | Jinja2 auto-escapes HTML output; verified by test |
| Input validation | Pydantic validates all input before database operations |
| No secrets in repo | `.gitignore` excludes `.env`, database files; no hardcoded credentials |
| Demo data only | No real student credentials or personal data collected |
