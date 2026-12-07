# TaskTrack — Presentation Slides

> These slides are written in Markdown for easy conversion to any slide tool (PowerPoint, Google Slides, Marp, reveal.js). Each `---` marks a new slide.

---

## Slide 1: Title

# TaskTrack
### Academic Assignment Tracker

**CCA Team Project — Software Engineering & Project Management**

Team: Member A, Member B, Member C, Member D

Date: December 2026

*(Replace with actual names before presenting)*

---

## Slide 2: Problem & Objectives

### The Problem
Students struggle to track assignments across multiple courses. Deadlines are scattered across notes, emails, and LMS platforms, leading to missed or forgotten work.

### Our Solution
A simple web application that lets a student:
- **Create** assignments with title, subject, and due date
- **View** all assignments with status and overdue indicators
- **Edit, delete, and complete** assignments
- **Filter** by status (All / Pending / Completed)
- **Persist** data locally in SQLite

---

## Slide 3: Technology Stack

| Layer | Technology |
|---|---|
| Frontend | HTML5, CSS3, Vanilla JavaScript, Jinja2 Templates |
| Backend | Python FastAPI, Pydantic v2 |
| Database | SQLite 3 via SQLAlchemy 2.x ORM |
| Server | Uvicorn (ASGI) |
| Testing | pytest + httpx |
| Tools | GitHub, Trello, draw.io, PlantUML |

---

## Slide 4: Process Model

### Iterative Development

```
Requirements & Planning
    -> Iteration 1: Core Backend (DB + API)
    -> Iteration 2: Frontend & Validation (HTML/CSS/JS)
    -> Iteration 3: Status & Overdue Logic
    -> Iteration 4: Documentation & Diagrams
    -> Integration & Delivery
```

**Why Iterative?**
- Working software after every iteration
- Feedback loop catches issues early
- Diagrams reflect actual implementation
- Natural evidence for CCA assessment

---

## Slide 5: Project Plan Summary

### 8-Day Schedule

| Days 1–2 | Days 3–4 | Days 5–6 | Days 7–8 |
|---|---|---|---|
| Requirements, planning, process model, DB layer | Schemas, CRUD, API, templates, CSS, JS | Workflow testing, status toggle, overdue, diagrams | Report, slides, checklist, rehearse, submit |

### 8 Milestones
M1 Requirements Frozen -> M2 Planning Complete -> M3 Backend MVP -> M4 Frontend MVP -> M5 Feature Complete -> M6 Diagrams Complete -> M7 Report Draft -> M8 Submission Ready

---

## Slide 6: Live Demo

### Demo Workflow

1. **Create** — Add "Math Homework" with subject, due date, description
2. **View** — See it in the assignment list with "Pending" status
3. **Edit** — Change the title and description
4. **Complete** — Toggle status to "Completed"
5. **Overdue** — Create a past-due assignment, see red "OVERDUE" badge
6. **Filter** — Switch between All / Pending / Completed
7. **Delete** — Remove an assignment with confirmation dialog
8. **Validation** — Submit empty form, see error messages
9. **Persistence** — Restart server, verify data survives

*(Run the app: `uvicorn app.main:app --reload` and open http://127.0.0.1:8000)*

---

## Slide 7: Architecture

```
Browser (Client)                    FastAPI Application (Server)
+-----------+--------+--------+     +--------+-----------+------+--------+
| HTML/Jinja| CSS    | JS     | <-> | Routes | Pydantic  | CRUD | Models |
+-----------+--------+--------+     +--------+-----------+------+--------+
                                                                    |
                                                              SQLite (DB)
```

- 3-layer architecture: Client, Server, Data
- Local deployment only (Uvicorn on localhost:8000)
- No external services or authentication

---

## Slide 8: DFD Diagrams

### Level 0 (Context)
- One entity (Student), one process (TaskTrack System)
- Flows: Assignment Data in, Assignment List out

### Level 1 (System)
- 3 processes: Manage Assignment, Display Assignments, Validate Input
- 1 data store: D1 Assignment Data Store

### Level 2 (Manage Assignment)
- 4 sub-processes: Create, Edit, Delete, Change Status
- Balanced inputs/outputs with Level 1

*(Show diagrams rendered from PlantUML files)*

---

## Slide 9: Sequence Diagram & State Transition

### Sequence Diagram
- **Normal flow:** Student -> Browser -> FastAPI -> Pydantic -> CRUD -> SQLite -> 201 Created
- **Error flow:** Student -> Browser -> FastAPI -> Pydantic (fails) -> 422 Error -> no record saved

### State Transition
- Two states only: **Pending** and **Completed**
- Toggle via PATCH endpoint
- **Overdue is computed, not stored:** `due_date < today AND status != Completed`

---

## Slide 10: Testing

### Test Coverage: 5 test files, 100+ test cases

| Test File | Focus | Key Tests |
|---|---|---|
| test_database.py | Schemas, CRUD, persistence | Create, read, update, delete, toggle, filter, session persistence |
| test_api.py | FastAPI endpoints | All 6 endpoints, status codes, error responses, HTML pages |
| test_validation.py | Input validation | Missing/empty/invalid fields, error format, no invalid records created |
| test_overdue.py | Overdue logic | 9 unit tests (date/status combos), 6 API tests, 7 HTML indicator tests, 3 filter tests |
| test_workflow.py | End-to-end | Full lifecycle, edge cases, XSS prevention, boundary values |

**All tests pass.**

---

## Slide 11: Ethics & Professional Considerations

| Area | Mitigation |
|---|---|
| **Privacy** | Demo data only; no real credentials; local storage |
| **Security** | Parameterised queries (SQLAlchemy); Pydantic validation; Jinja2 XSS escaping |
| **Accessibility** | ARIA labels, keyboard nav, skip link, WCAG AA contrast |
| **IP** | All libraries permissively licensed and cited |
| **Accuracy** | Overdue rule defined precisely and tested exhaustively |
| **Transparency** | Limitations documented; honest Git/Trello history |

---

## Slide 12: Tools & Collaboration

### GitHub
- Organised folder structure (requirements, planning, diagrams, app, tests, report, presentation)
- Meaningful commits reflecting real work by each member

### Trello
- Columns: Backlog -> To Do -> In Progress -> Review -> Done
- Cards with owner, priority, due date for every deliverable

### Evidence
- Git log shows incremental development across iterations
- Trello board shows task ownership and progress

---

## Slide 13: Limitations & Future Work

### Current Limitations
- Single-user, local deployment only
- No authentication or multi-user support
- SQLite single-writer constraint
- No email reminders or notifications

### Potential Future Enhancements
- User authentication for multi-student use
- Cloud deployment for remote access
- Email/push notification reminders
- Priority levels and sorting options
- Calendar view integration

---

## Slide 14: Conclusion

### What We Delivered
- A fully working assignment tracker meeting all 9 functional requirements
- Comprehensive test suite (100+ tests, all passing)
- Complete design documentation (DFDs, sequence diagram, architecture)
- Thorough project planning (WBS, schedule, risk register)
- Ethics and professional responsibility assessment

### Key Takeaway
TaskTrack demonstrates that a small, well-scoped project with disciplined iterative development, proper testing, and consistent documentation can deliver a reliable tool that solves a real student problem.

---

## Slide 15: Q&A

### Questions?

**Run the app:**
```
uvicorn app.main:app --reload
```

**Repository structure:** See README.md

**Thank you!**
