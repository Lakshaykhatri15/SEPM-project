# Process Model: Iterative Development

## Selected Model

**Iterative Development** — the project is built and reviewed in short, focused iterations. Each iteration produces a small working increment of the system that is tested and refined before moving to the next.

## Process Model Diagram

The diagram is provided in `process_model.puml` (PlantUML source). The overall structure is:

```
Requirements & Planning
        │
        ▼
┌─── Iteration 1: Core Backend ───┐
│  Plan → Build → Test → Review   │
└─────────────────────────────────┘
        │
        ▼
┌─── Iteration 2: Frontend & Validation ──┐
│  Plan → Build → Test → Review            │
└──────────────────────────────────────────┘
        │
        ▼
┌─── Iteration 3: Status & Overdue Logic ──┐
│  Plan → Build → Test → Review             │
└───────────────────────────────────────────┘
        │
        ▼
┌─── Iteration 4: Documentation & Diagrams ──┐
│  Plan → Build → Review → Cross-check       │
└─────────────────────────────────────────────┘
        │
        ▼
Integration & Delivery
```

Each iteration follows a **Plan → Build → Test → Review** cycle.

## Phases and Iterations

| Phase / Iteration | Focus | Key Outputs |
|---|---|---|
| Requirements & Planning | Define scope, requirements, plan, risks | Problem statement, FR/NFR docs, WBS, schedule, Trello board, GitHub repo |
| Iteration 1 — Core Backend | Database and API layer | SQLite schema, SQLAlchemy models, FastAPI CRUD endpoints, passing API tests |
| Iteration 2 — Frontend & Validation | User interface and input checks | HTML templates, CSS styling, JS interactivity, client + server validation |
| Iteration 3 — Status & Overdue Logic | Status toggle, overdue detection, filtering | Working status changes, overdue badges, filter buttons, full test coverage |
| Iteration 4 — Documentation & Diagrams | Design diagrams and data dictionary | DFD Level 0/1/2, data dictionary, sequence diagram, architecture diagram |
| Integration & Delivery | Report, ethics, presentation, final checks | Final report, slides, ethics table, acceptance checklist passed, submission |

## Justification: Why Iterative for TaskTrack

### 1. Small scope with progressive refinement
TaskTrack has a deliberately limited feature set (9 functional requirements). An iterative model allows the team to build a working slice early (backend CRUD in Iteration 1) and progressively layer on the frontend, validation, and status logic. Each iteration produces a testable increment, so problems are caught early rather than at the end.

### 2. Feedback between iterations
After each iteration's review step, the team can identify issues — such as a validation gap, an inconsistency in the overdue logic, or a UI problem — and address them in the next iteration. This built-in feedback loop is more practical than a pure waterfall approach where testing happens only after all coding is complete.

### 3. Manageable risk for a student team
The team has a fixed, short timeline. Iterative development reduces risk by ensuring that a working (if incomplete) system exists after every iteration. If time runs short, the team has a functional core rather than a half-finished monolith. The risk register and review steps in each iteration also keep the team aware of blockers.

### 4. Diagrams and documentation benefit from a working system
By building the application in Iterations 1–3 before creating design diagrams in Iteration 4, the team documents what was actually built rather than speculating. This produces diagrams (DFDs, sequence diagrams, architecture) that accurately reflect the implementation, with consistent terminology across code and documentation.

### 5. Fits the CCA assessment criteria
The CCA evaluates the software engineering process — not just the working application. An iterative model provides natural evidence of planning, incremental progress, testing, and review. The Trello board and Git commit history show work moving through iterations, which directly supports the collaboration and process deliverables.

### Why not Waterfall?
A pure waterfall model requires completing all requirements and design before any coding begins. For a small project with a short deadline, this front-loads effort into documentation before the team understands the practical challenges. Errors discovered late in waterfall are expensive to fix. Iterative development is a better fit because the team can learn from each working increment.

### Why not Agile/Scrum?
Full Scrum requires roles (Product Owner, Scrum Master), ceremonies (daily standups, sprint retrospectives), and artefacts (product backlog, sprint backlog, burndown charts) that add overhead to a small student team with a single deliverable. The iterative model borrows Agile's core idea — build, test, and improve in short cycles — without the process overhead that would not add value at this scale.
