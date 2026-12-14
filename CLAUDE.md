# TaskTrack — CCA Team Project

## Overview

TaskTrack is a small web application that lets a student record academic assignments, set due dates, view assignments, change completion status, and identify overdue work.

**Tech Stack:** HTML, CSS, JavaScript · **Python FastAPI** · SQLite · Git/GitHub · Trello · draw.io / PlantUML

---

## Repository Structure

```
/requirements/     — problem statement, functional/non-functional requirements, assumptions
/planning/         — WBS, schedule, task allocation, milestones, risk register
/diagrams/         — DFD 0/1/2, data dictionary, sequence diagram, architecture, process-model
/app/              — frontend, FastAPI application, database code
  /app/static/     — CSS, JS
  /app/templates/  — HTML (Jinja2 templates)
  /app/main.py     — FastAPI entry point
  /app/models.py   — SQLAlchemy / SQLite models
  /app/schemas.py  — Pydantic request/response schemas
  /app/crud.py     — database CRUD operations
  /app/database.py — DB engine, session, Base
/tests/            — core workflow and validation tests
/report/           — final report source and exported PDF
/presentation/     — slides and demo checklist
README.md          — purpose, team, stack, setup, usage, limitations
```

---

## Data Model (single table)

| Field       | Type          | Rule                                      |
|-------------|---------------|--------------------------------------------|
| id          | INTEGER       | Primary key, auto-generated                |
| title       | TEXT NOT NULL  | Required                                   |
| subject     | TEXT NOT NULL  | Required                                   |
| description | TEXT          | Optional                                   |
| due_date    | DATE NOT NULL | Required, stored as YYYY-MM-DD             |
| status      | TEXT NOT NULL  | "Pending" or "Completed" only              |
| created_at  | DATETIME      | Auto-set on creation                       |

---

## 15 Phases of Work

### Phase 1 — Project Setup & Repository Initialization
- Create GitHub repository with the folder structure above
- Initialize Python virtual environment
- Install FastAPI, Uvicorn, SQLAlchemy, Jinja2, python-multipart, aiosqlite
- Create `requirements.txt`
- Write initial `README.md` (purpose, team members/roles, stack, setup steps)
- Set up `.gitignore` (venv, __pycache__, *.db, .env)
- Create Trello board with columns: Backlog → To Do → In Progress → Review → Done

### Phase 2 — Requirements Documentation
- Write problem statement, objectives, stakeholders
- Document scope and assumptions
- Write all 9 functional requirements (FR-01 through FR-09)
- Write all non-functional requirements (usability, reliability, maintainability, security, accessibility, performance)
- Save to `/requirements/` folder
- Create Trello cards for each deliverable with owner, priority, due date

### Phase 3 — Process Model & Justification
- Select iterative development as the process model
- Create process-model diagram (draw.io or PlantUML) showing iterations
- Write justification: why iterative suits a small student project with short timeline
- Define iteration phases (plan → build → review → refine)
- Save diagram and write-up to `/diagrams/`

### Phase 4 — Project Planning (WBS, Schedule, Risks)
- Create Work Breakdown Structure (WBS) covering all deliverables
- Assign task owners, duration estimates, dependencies
- Define milestones (requirements frozen, app MVP, diagrams done, report draft, final submission)
- Build schedule / Gantt chart
- Write risk register (at least 6 risks with likelihood, impact, mitigation)
- Save to `/planning/`

### Phase 5 — Database Layer (SQLite + SQLAlchemy)
- Create `/app/database.py` — SQLAlchemy engine, SessionLocal, Base (using SQLite)
- Create `/app/models.py` — Assignment model matching the data model table
- Create `/app/schemas.py` — Pydantic schemas:
  - `AssignmentCreate` (title, subject, description?, due_date)
  - `AssignmentUpdate` (all fields optional)
  - `AssignmentResponse` (all fields + id, created_at, is_overdue computed)
- Write DB initialization script (create tables on startup)
- Test that the database file is created and persists

### Phase 6 — FastAPI Backend (CRUD Endpoints)
- Create `/app/main.py` — FastAPI app instance, lifespan for DB init
- Create `/app/crud.py` — CRUD functions:
  - `create_assignment(db, data)` → INSERT
  - `get_assignments(db, status_filter?)` → SELECT with optional filter
  - `get_assignment(db, id)` → SELECT by id
  - `update_assignment(db, id, data)` → UPDATE
  - `delete_assignment(db, id)` → DELETE
- Define API routes:
  - `POST /assignments` — create (validate required fields, reject invalid dates)
  - `GET /assignments?status=` — list all, with optional status filter
  - `GET /assignments/{id}` — get one
  - `PUT /assignments/{id}` — edit
  - `DELETE /assignments/{id}` — delete
  - `PATCH /assignments/{id}/status` — toggle Pending ↔ Completed
- Use parameterized queries (SQLAlchemy handles this) — never raw string interpolation
- Return proper HTTP status codes and error messages

### Phase 7 — Input Validation & Error Handling
- Pydantic validators on `AssignmentCreate`:
  - title: required, non-empty, max 200 chars
  - subject: required, non-empty, max 100 chars
  - due_date: required, valid date format YYYY-MM-DD, must not be in the distant past
  - status: must be "Pending" or "Completed" only
- FastAPI exception handlers for:
  - 404 — assignment not found
  - 422 — validation errors with human-readable messages
  - 500 — unexpected server errors
- Test: submitting without title, invalid date, missing due_date all return clear error messages and do NOT create records

### Phase 8 — Frontend HTML/CSS/JS (Templates)
- Create base HTML template with navigation and layout
- Create assignment list page (`/`):
  - Table/cards showing title, subject, due date, status
  - Visual indicator for overdue assignments (red/highlighted)
  - Filter buttons/dropdown for All / Pending / Completed
  - Delete button with confirmation dialog
  - Edit button linking to edit form
  - Status toggle button (Pending ↔ Completed)
- Create assignment form page (`/new` and `/edit/{id}`):
  - Fields: title, subject, description (optional), due date (date picker)
  - Client-side required-field validation
  - Error display area for server validation messages
- Use Jinja2 templates served by FastAPI (`Jinja2Templates`)
- CSS: readable contrast, responsive layout, accessible labels, keyboard-operable controls

### Phase 9 — Overdue Logic & Status Management
- Backend: compute `is_overdue` = (due_date < today AND status != "Completed")
- Display overdue assignments with a clear visual label (e.g., red "OVERDUE" badge)
- Overdue is NOT a status — it is a computed display property
- State transitions: only Pending ↔ Completed allowed
- Marking an overdue assignment as Completed removes the overdue indicator
- Test cases:
  - Assignment due yesterday, status Pending → shows overdue
  - Assignment due today, status Pending → NOT overdue (due today is not past due)
  - Assignment due yesterday, status Completed → NOT overdue
  - Assignment due tomorrow, status Pending → NOT overdue

### Phase 10 — Testing
- Create `/tests/` with pytest tests:
  - `test_crud.py` — unit tests for all CRUD operations
  - `test_validation.py` — invalid input rejected, valid input accepted
  - `test_overdue.py` — overdue logic for all date/status combinations
  - `test_api.py` — FastAPI TestClient integration tests for each endpoint
- Test data persistence: create assignment → restart app → assignment still present
- Test delete confirmation flow
- Test filter by status returns correct subset
- All tests pass before proceeding

### Phase 11 — DFD Diagrams & Data Dictionary
- **DFD Level 0:** One process (TaskTrack System), one external entity (Student), data flows (assignment data in, assignment list out)
- **DFD Level 1:** Break into processes — Manage Assignment, Display Assignments, Validate Input; show Assignment Data Store; named data flows
- **DFD Level 2:** Decompose "Manage Assignment" into Create, Edit, Delete, Change Status sub-processes; maintain balanced inputs/outputs
- **Data Dictionary:** Define every data flow, data store, and data element from the DFDs
- Ensure names are consistent across all three DFD levels and the data dictionary
- Save all to `/diagrams/`

### Phase 12 — Sequence Diagram, State Diagram & Architecture Diagram
- **Sequence diagram — normal flow:** Student → Browser → FastAPI → SQLite → response → updated list displayed
- **Sequence diagram — error flow:** Student submits missing title → FastAPI validation rejects → error message displayed → no record saved
- **State transition explanation:** Pending → Completed (and reverse); overdue is a computed display property, not a state
- **Architecture diagram:** Browser/UI ↔ FastAPI (validation, routing) ↔ SQLAlchemy ↔ SQLite; label all technologies; note: local deployment, single-user, scalability limits (no auth, no concurrent multi-user, SQLite single-writer)
- Save all to `/diagrams/`

### Phase 13 — Ethics, Security & Professional Responsibilities
- Complete the ethics/risk table covering ALL areas:
  - **Privacy:** only demo/sample data; no real student credentials collected
  - **Security:** parameterized queries (SQLAlchemy), input validation (Pydantic), no secrets in repo
  - **Accessibility/Fairness:** readable contrast, form labels, keyboard navigation
  - **Intellectual Property:** cite all libraries, templates, external sources
  - **Accuracy:** overdue logic defined and tested
  - **Transparency/Accountability:** document assumptions, limitations, member contributions
- Save to `/requirements/` or include directly in report

### Phase 14 — Report & Presentation Assembly
- Assemble final report following this structure:
  1. Cover page (title, course, team, date)
  2. Introduction (problem, objectives, scope, stakeholders)
  3. Requirements (FR/NFR, assumptions)
  4. Process Model (diagram, phases, justification)
  5. Project Plan (WBS, schedule, milestones, risks)
  6. Software Design (DFD 0/1/2, data dictionary, sequence diagram, architecture)
  7. Tools & Collaboration (Trello board, GitHub repo, contribution evidence)
  8. Ethics & Professional Considerations
  9. Conclusion & References
- Build presentation slides:
  - Live demo of create → list → edit → complete → filter → delete workflow
  - Show diagrams, project board, repository
  - Every member presents their part
- Save to `/report/` and `/presentation/`

### Phase 15 — Integration Check, Rehearsal & Submission
- Run the full acceptance checklist:
  - [ ] App: create, list, edit, delete, complete assignments works
  - [ ] Data persists after restart
  - [ ] Validation errors do not create invalid records
  - [ ] Overdue logic correct for all cases
  - [ ] DFD 0/1/2 names consistent and flows balanced
  - [ ] Data dictionary matches DFDs
  - [ ] Sequence diagram covers normal + error flow
  - [ ] Architecture diagram labels tech, deployment, limitations
  - [ ] Process model justified and matches plan
  - [ ] WBS, schedule, owners, dependencies, milestones, risk register present
  - [ ] Ethics table covers all required areas
  - [ ] GitHub README, folders, meaningful commits present
  - [ ] Trello board shows tasks, owners, dates, milestones, statuses
  - [ ] Report has all sections
  - [ ] Presentation demonstrates app + diagrams + board + repo
  - [ ] Every member has contribution evidence
  - [ ] All sources cited; no secrets or personal data committed
- Fix any gaps found
- Rehearse presentation (each member speaks)
- Final commit, tag release, submit

---

### Phase 16 — Polish & Professional UI
- UI overhaul: modern SaaS-style design with dark mode (prefers-color-scheme), toast notifications, accessible `<dialog>` delete confirmation, in-place status toggle, relative due dates
- Fix XSS vulnerability in delete button (use data attributes + event delegation)
- Split requirements.txt into runtime and dev dependencies
- Add friendly HTML 404 page (not raw JSON)
- Add search box (title + subject), sortable table columns, subject filter dropdown
- Add `scripts/seed.py` with 12 realistic sample assignments
- Add `/health` endpoint for readiness checks
- Add GitHub Actions CI workflow (pytest + ruff)
- Update README with badges and professional formatting
- Add CHANGELOG.md
- Keep FR-01–FR-09 scope and out-of-scope list unchanged; these are UX polish, not new functional requirements

---

## Key Rules

- **FastAPI replaces Flask** — use Pydantic for validation, Uvicorn to run, SQLAlchemy for ORM
- Keep scope deliberately small — do NOT add features beyond the 9 functional requirements
- Keep terminology consistent across requirements, code, diagrams, report, and slides
- Use sample/demo data only — never real student credentials
- Every team member must understand and be able to explain the full project
- AI-generated material must be reviewed; every member must explain their submitted work
- Use meaningful commits reflecting actual work — do not fabricate commit history
