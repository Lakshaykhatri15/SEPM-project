# TaskTrack

![CI](https://github.com/YOUR_USERNAME/SEPM-project/actions/workflows/ci.yml/badge.svg)
![Python](https://img.shields.io/badge/python-3.12-blue)
![License](https://img.shields.io/badge/license-MIT-green)

A web application that lets students record academic assignments, set due dates, track completion status, and identify overdue work.

![TaskTrack Screenshot](docs/screenshot.png)
<!-- Replace with an actual screenshot after running the app -->

---

## Technology Stack

| Layer       | Technology                          |
|-------------|-------------------------------------|
| Frontend    | HTML, CSS (custom properties), JS   |
| Backend     | Python FastAPI                      |
| Database    | SQLite via SQLAlchemy 2.x           |
| Templates   | Jinja2                              |
| Validation  | Pydantic v2                         |
| Testing     | pytest + httpx                      |
| CI          | GitHub Actions (pytest + ruff)      |

## Quick Start

```bash
# Clone and set up
git clone https://github.com/YOUR_USERNAME/SEPM-project.git
cd SEPM-project
python3 -m venv venv
source venv/bin/activate    # macOS/Linux
venv\Scripts\activate       # Windows

# Install dependencies
pip install -r requirements.txt        # runtime only
pip install -r requirements-dev.txt    # includes test/lint tools

# Seed sample data (optional)
python -I scripts/seed.py

# Run the application
uvicorn app.main:app --reload
```

Open **http://127.0.0.1:8000** in your browser.

## Features

- **CRUD operations** — Create, view, edit, and delete assignments
- **Status management** — Toggle between Pending and Completed (in-place, no reload)
- **Overdue detection** — Computed indicator with visual badge, not a stored status
- **Search** — Filter assignments by title or subject in real time
- **Sorting** — Click column headers to sort by title, subject, due date, or status
- **Subject filter** — Dropdown to narrow by subject
- **Dark mode** — Automatic detection via `prefers-color-scheme`
- **Relative dates** — "Due in 3 days", "2 days overdue" hints
- **Responsive design** — Card layout on mobile, table on desktop
- **Accessibility** — WCAG AA contrast, ARIA labels, skip-link, keyboard navigation
- **Toast notifications** — Non-blocking feedback for actions
- **Input validation** — Client-side and server-side with friendly error messages
- **Data persistence** — SQLite database survives restarts

## API Endpoints

| Method  | Endpoint                        | Description             |
|---------|---------------------------------|-------------------------|
| GET     | `/`                             | Home page (HTML)        |
| GET     | `/new`                          | New assignment form     |
| GET     | `/edit/{id}`                    | Edit assignment form    |
| POST    | `/assignments`                  | Create assignment       |
| GET     | `/assignments`                  | List all (JSON)         |
| GET     | `/assignments/{id}`             | Get one (JSON)          |
| PUT     | `/assignments/{id}`             | Update assignment       |
| DELETE  | `/assignments/{id}`             | Delete assignment       |
| PATCH   | `/assignments/{id}/status`      | Toggle status           |
| GET     | `/health`                       | Health check            |

## Project Structure

```
app/               — FastAPI application
  static/          — CSS, JavaScript
  templates/       — Jinja2 HTML templates
  main.py          — routes and exception handlers
  models.py        — SQLAlchemy model
  schemas.py       — Pydantic schemas
  crud.py          — database operations
  database.py      — engine, session, base
scripts/           — seed.py (demo data)
tests/             — 150+ pytest tests
requirements/      — problem statement, FR/NFR, assumptions, ethics
planning/          — WBS, schedule, milestones, risk register
diagrams/          — DFD 0/1/2, sequence, architecture, process model
.github/workflows/ — CI pipeline
```

## Testing

```bash
pytest tests/ -v
```

150+ tests covering CRUD, validation, overdue logic, API endpoints, and end-to-end workflows.

## Limitations

- Single-user, local deployment only
- No authentication or multi-user support
- SQLite single-writer constraint
- Uses sample/demo data only — no real student credentials
