# TaskTrack — Final Project Report

## CCA Team Project

**Course:** Software Engineering & Project Management

**Date:** December 2026

**Team Members:** Member A, Member B, Member C, Member D

*(Replace with actual names and student IDs before submission)*

---

## Table of Contents

1. Introduction
2. Requirements
3. Process Model
4. Project Plan
5. Software Design
6. Tools & Collaboration
7. Ethics & Professional Considerations
8. Conclusion & References

---

## 1. Introduction

### 1.1 Problem Statement

Students managing academic assignments often face difficulty keeping track of multiple deadlines spread across different courses. Assignment details and due dates can be scattered across handwritten notes, messaging apps, emails, and learning management systems, making it easy to overlook pending work or miss deadlines. Without a centralised and simple tracking tool, students may lose visibility over what is due, what is overdue, and what has been completed.

### 1.2 Objectives

1. Provide a simple, single-user web application where a student can record assignments with a title, subject, optional description, and due date.
2. Allow the student to view all saved assignments, clearly showing each assignment's status (Pending or Completed) and whether it is overdue.
3. Enable the student to edit, delete, and change the status of assignments.
4. Automatically identify overdue assignments based on the due date and current date.
5. Validate all user input and reject incomplete or invalid data with helpful error messages.
6. Persist all assignment data in a local SQLite database so records survive application restarts.

### 1.3 Scope

**In Scope:**
- Create, read, update, and delete (CRUD) operations for assignments
- Status management: toggle between Pending and Completed
- Overdue detection: highlight assignments whose due date has passed and are not completed
- Filtering assignments by status (All, Pending, Completed)
- Input validation on both client side and server side
- Data persistence using SQLite
- Local deployment for demonstration purposes

**Out of Scope:**
- AI features, chatbots, or recommendation systems
- Email, push notifications, calendar synchronisation, or reminders
- Multi-user collaboration, teacher/admin portals, or role-based permissions
- Mobile applications, payment features, or external API integrations
- Complex authentication or collection of real student credentials

### 1.4 Stakeholders

| Stakeholder | Role | Interest |
|---|---|---|
| Student (primary user) | End user of the application | Needs a straightforward way to track assignments and deadlines |
| Development team | Builds and tests the application | Responsible for delivering a working system with proper documentation |
| Course instructor | Evaluates the project | Assesses the software engineering process, deliverables, and working system |

---

## 2. Requirements

### 2.1 Functional Requirements

| ID | Requirement | Priority | Acceptance Criteria |
|---|---|---|---|
| FR-01 | The system shall allow a student to create an assignment with a title, subject, and due date. | Must | A new assignment record is saved with the provided title, subject, due date, and default status "Pending". An optional description may also be provided. |
| FR-02 | The system shall save assignment data persistently in SQLite. | Must | After creating or editing an assignment, restarting the application and reloading the page shows the saved data unchanged. |
| FR-03 | The system shall display the saved assignment list and each assignment's status. | Must | The home page shows a table/list of all assignments with title, subject, due date, and status columns. |
| FR-04 | The system shall allow a student to edit an assignment. | Must | Clicking "Edit" opens a pre-filled form. Submitting valid changes updates the record and the list reflects the changes. |
| FR-05 | The system shall allow a student to delete an assignment after confirmation. | Must | Clicking "Delete" shows a confirmation dialog. Confirming removes the record from the database and the list. |
| FR-06 | The system shall allow status changes between Pending and Completed. | Must | A toggle button switches the status. A Pending assignment becomes Completed and vice versa. |
| FR-07 | The system shall filter assignments by status. | Should | Filter buttons for All, Pending, and Completed are available. Selecting a filter shows only matching assignments. |
| FR-08 | The system shall identify an assignment as overdue when its due date is before today and its status is not Completed. | Must | An assignment with a past due date and status "Pending" displays an "OVERDUE" badge and row highlighting. |
| FR-09 | The system shall validate required fields and show a helpful error for invalid input. | Must | Submitting a form with a missing or invalid field is rejected with a specific error message. No record is created or modified. |

### 2.2 Non-Functional Requirements

| ID | Category | Requirement |
|---|---|---|
| NFR-01 | Usability | Forms and status labels should be understandable without training. A new user can create an assignment within 60 seconds. |
| NFR-02 | Reliability | Valid changes should be saved and visible after refresh or restart with zero data loss. |
| NFR-03 | Maintainability | Code is organised into distinct layers: templates (UI), FastAPI routes and Pydantic schemas (application logic), and SQLAlchemy models with CRUD functions (data access). |
| NFR-04 | Security / Privacy | Use sample data only; validate inputs; do not commit secrets or personal information. All queries use parameterised statements. |
| NFR-05 | Accessibility | All form inputs have associated `<label>` elements. Text meets WCAG AA contrast ratio. All interactive elements are keyboard-navigable. |
| NFR-06 | Performance | The page loads and displays up to 100 assignments within 2 seconds on a standard local machine. |

### 2.3 Assumptions and Constraints

**Assumptions:**
1. The application serves one student at a time on a local machine.
2. All data entered is fictional/demo data.
3. A modern web browser with JavaScript enabled is available.
4. Python 3.10+ and pip are installed on the demonstration machine.
5. SQLite is sufficient for the expected data volume.

**Constraints:**
1. Only features listed in FR-01 through FR-09 will be implemented.
2. Technology stack is fixed: Python FastAPI, SQLAlchemy, SQLite, HTML/CSS/JS with Jinja2.
3. The project must be completed within the CCA timeline.

---

## 3. Process Model

### 3.1 Selected Model: Iterative Development

The project follows an iterative development process model. Each iteration produces a small working increment that is tested and refined before moving to the next.

### 3.2 Iterations

| Iteration | Focus | Key Outputs |
|---|---|---|
| Requirements & Planning | Define scope, requirements, plan, risks | Problem statement, FR/NFR docs, WBS, schedule, risk register |
| Iteration 1 — Core Backend | Database and API layer | SQLite schema, SQLAlchemy models, FastAPI CRUD endpoints |
| Iteration 2 — Frontend & Validation | User interface and input checks | HTML templates, CSS styling, JS interactivity, validation |
| Iteration 3 — Status & Overdue Logic | Status toggle, overdue detection, filtering | Working status changes, overdue badges, filter buttons |
| Iteration 4 — Documentation & Diagrams | Design diagrams and data dictionary | DFD Level 0/1/2, data dictionary, sequence diagram, architecture diagram |
| Integration & Delivery | Report, ethics, presentation, final checks | Final report, slides, ethics table, acceptance checklist |

### 3.3 Justification

1. **Small scope with progressive refinement:** An iterative model allows the team to build a working slice early and progressively layer on features. Each iteration produces a testable increment.
2. **Feedback between iterations:** After each review step, issues are identified and addressed in the next iteration rather than being discovered only after all coding is complete.
3. **Manageable risk:** A working (if incomplete) system exists after every iteration. If time runs short, the team has a functional core rather than a half-finished monolith.
4. **Accurate diagrams:** Building the application before creating design diagrams means the diagrams reflect what was actually built, with consistent terminology.
5. **CCA assessment evidence:** The iterative model provides natural evidence of planning, incremental progress, testing, and review through the Trello board and Git commit history.

**Diagram:** See `diagrams/process_model.puml`

---

## 4. Project Plan

### 4.1 Work Breakdown Structure (WBS)

The WBS decomposes the project into 10 top-level work packages:

| WBS ID | Work Package | Description |
|---|---|---|
| 1.1 | Project Initiation | Set up all tools, repository, board, and environment |
| 1.2 | Requirements | Document all functional and non-functional requirements |
| 1.3 | Process Model & Planning | Select process model, create WBS, schedule, and risk register |
| 1.4 | Iteration 1 | Build and test the database layer and FastAPI CRUD endpoints |
| 1.5 | Iteration 2 | Build and test the HTML/CSS/JS frontend with input validation |
| 1.6 | Iteration 3 | Implement and test status toggle, overdue logic, and filtering |
| 1.7 | Iteration 4 | Create all design diagrams and data dictionary |
| 1.8 | Ethics | Document ethical issues, impacts, and mitigations |
| 1.9 | Report & Presentation | Assemble the final report and build presentation slides |
| 1.10 | Integration & Submission | Run checklist, fix gaps, rehearse, and submit |

**Full WBS diagram:** See `planning/wbs.md`

### 4.2 Schedule & Gantt Chart

The project is planned over 8 working days (Dec 8–15):

| Day | Date | Key Activities | Milestone |
|---|---|---|---|
| 1 | Dec 8 | Problem statement, requirements, GitHub/Trello setup | — |
| 2 | Dec 9 | Process model, WBS, schedule, risk register, database layer | M1: Requirements Frozen, M2: Planning Complete |
| 3 | Dec 10 | Pydantic schemas, CRUD functions, FastAPI endpoints | — |
| 4 | Dec 11 | Test API, HTML templates, CSS, JS, validation | M3: Backend MVP |
| 5 | Dec 12 | Full workflow testing, status toggle, overdue logic, filters | M4: Frontend MVP, M5: Feature Complete |
| 6 | Dec 13 | DFD diagrams, sequence diagram, architecture diagram, ethics | — |
| 7 | Dec 14 | Data dictionary, cross-check diagrams, report sections, cover page | M6: Diagrams Complete, M7: Report Draft |
| 8 | Dec 15 | Slides, checklist, rehearsal, final commit, submit | M8: Submission Ready |

**Critical Path:** Requirements → Backend → Frontend → Feature Complete → Diagrams → Report → Submit

**Gantt chart:** See `planning/gantt_chart.puml`

### 4.3 Task Allocation

| Member | Primary Responsibilities |
|---|---|
| Member A | Requirements, frontend templates/CSS, report sections 1–4, cover page |
| Member B | Repo setup, backend (database, CRUD, API), JS, validation, testing, final submission |
| Member C | Trello board, process model, WBS/schedule, DFD diagrams, architecture, report sections 5–6 |
| Member D | Risk register, data dictionary, sequence diagram, state transition, ethics, report sections 7–8 |

**Full task table:** See `planning/task_allocation.md`

### 4.4 Milestones

| ID | Milestone | Target |
|---|---|---|
| M1 | Requirements Frozen | Day 1 |
| M2 | Planning Complete | Day 2 |
| M3 | Backend MVP | Day 3 |
| M4 | Frontend MVP | Day 4 |
| M5 | Feature Complete | Day 4 |
| M6 | Diagrams Complete | Day 6 |
| M7 | Report Draft | Day 6 |
| M8 | Submission Ready | Day 7 |

### 4.5 Risk Register

Ten risks were identified, assessed for likelihood and impact, and assigned mitigation strategies. The highest-severity risks are:

| ID | Risk | Severity | Mitigation |
|---|---|---|---|
| R1 | Team member unavailable during critical phase | High | Ensure knowledge sharing; keep all work in shared repo |
| R6 | Incorrect overdue logic for edge cases | High | Define rule clearly; write exhaustive test cases |
| R3 | Database corruption or data loss | Medium | Use Git for code; .gitignore excludes DB; sample data only |
| R9 | Accidentally committing secrets | Medium | Use .gitignore; review git status before every commit |

**Full risk register:** See `planning/risk_register.md`

---

## 5. Software Design

### 5.1 Data Model

The application uses a single database table:

| Field | Type | Rule |
|---|---|---|
| id | INTEGER | Primary key, auto-generated |
| title | TEXT NOT NULL | Required, 1–200 characters |
| subject | TEXT NOT NULL | Required, 1–100 characters |
| description | TEXT | Optional |
| due_date | DATE NOT NULL | Required, stored as YYYY-MM-DD |
| status | TEXT NOT NULL | "Pending" or "Completed" only (CHECK constraint) |
| created_at | DATETIME | Auto-set on creation (UTC) |

`is_overdue` is a **computed display property** (not stored): `due_date < today AND status != "Completed"`.

### 5.2 DFD Level 0 — Context Diagram

The context diagram shows TaskTrack as a single process (Process 0) interacting with one external entity (Student). Data flows include Assignment Data, Assignment List, Filter/Delete Requests, and Confirmation/Error Messages.

**Diagram:** See `diagrams/dfd_level0.puml`

### 5.3 DFD Level 1 — System Decomposition

Level 1 decomposes Process 0 into three processes and one data store:

| Process | Responsibility |
|---|---|
| 1.0 Manage Assignment | Create, edit, delete assignments and change status |
| 2.0 Display Assignments | Retrieve and format the assignment list with overdue indicators |
| 3.0 Validate Input | Check required fields, data types, field lengths, date format |

| Data Store | Description |
|---|---|
| D1 Assignment Data Store | SQLite `assignments` table |

**Diagram:** See `diagrams/dfd_level1.puml`

### 5.4 DFD Level 2 — Manage Assignment Decomposition

Level 2 decomposes Process 1.0 into four sub-processes:

| Process | Description |
|---|---|
| 1.1 Create Assignment | Inserts a new record with status="Pending" |
| 1.2 Edit Assignment | Modifies specified fields of an existing record |
| 1.3 Delete Assignment | Removes the record from D1 |
| 1.4 Change Status | Toggles status between Pending and Completed |

**Balancing:** All inputs/outputs at Level 2 match the inputs/outputs of Process 1.0 in Level 1.

**Diagram:** See `diagrams/dfd_level2.puml`

### 5.5 Data Dictionary

The data dictionary defines all data flows, data stores, and data elements used in the DFD diagrams. It includes:
- 14 named data flows with source, destination, and composition
- 1 data store (D1 — Assignment Data Store)
- 11 data elements with types, lengths, and constraints
- A consistency cross-reference mapping DFD elements to code and requirements

**Full data dictionary:** See `diagrams/data_dictionary.md`

### 5.6 Sequence Diagram

The sequence diagram covers two flows:

**Normal Flow (Successful Create):**
Student → Browser (client-side validation) → FastAPI (POST /assignments) → Pydantic (validate) → CRUD (create_assignment) → SQLite (INSERT) → response (201 Created with is_overdue) → redirect to home page

**Error Flow (Missing Title):**
Student → Browser → client-side check catches empty title → error displayed to student; no server request is made.

**Error Flow (Invalid Due Date):**
Student → Browser → FastAPI → Pydantic (validation fails) → 422 response with field-level error message → no record created.

**Diagram:** See `diagrams/sequence_diagram.puml`

### 5.7 State Transition

Assignments have exactly two states: **Pending** (default on creation) and **Completed**. The only transition is a toggle between them, triggered via `PATCH /assignments/{id}/status` or `PUT /assignments/{id}` with a status value.

**Overdue is NOT a state.** It is a computed display property: `due_date < today AND status != "Completed"`. Completing an overdue assignment immediately clears the overdue indicator. Reopening a past-due assignment restores it.

**Diagram and full explanation:** See `diagrams/state_transition.md`

### 5.8 Architecture Diagram

TaskTrack uses a **three-layer architecture**:

| Layer | Components | Technology |
|---|---|---|
| Browser (Client) | HTML Pages, CSS, JavaScript | Jinja2, style.css, app.js |
| FastAPI Application (Server) | Routes, Pydantic Validation, CRUD Operations, SQLAlchemy Models | FastAPI, Pydantic v2, SQLAlchemy 2.x |
| Data Layer | SQLite Database | SQLite 3 (tasktrack.db) |

**Deployment:** Local machine, Uvicorn on http://127.0.0.1:8000, no external services.

**Scalability Limits:**
- Single-user only (no authentication)
- SQLite single-writer constraint
- Local deployment only
- No caching (acceptable for small dataset)

**Security Measures:**
- SQL injection prevention (SQLAlchemy ORM with parameterised queries)
- XSS prevention (Jinja2 auto-escaping)
- Input validation (Pydantic)
- No secrets in repo (.gitignore)

**Diagram:** See `diagrams/architecture_diagram.puml`

---

## 6. Tools & Collaboration

### 6.1 Development Tools

| Tool | Purpose |
|---|---|
| Python 3.10+ | Programming language |
| FastAPI + Uvicorn | Web framework and ASGI server |
| SQLAlchemy 2.x | ORM for database access |
| Pydantic v2 | Request validation |
| SQLite 3 | Database engine |
| Jinja2 | Server-side HTML templates |
| pytest + httpx | Testing framework |

### 6.2 Project Management Tools

| Tool | Purpose |
|---|---|
| **GitHub** | Version control, code hosting, collaboration |
| **Trello** | Task management (Backlog → To Do → In Progress → Review → Done) |
| **draw.io / PlantUML** | Diagram creation |

### 6.3 Collaboration Evidence

- **GitHub repository:** Contains all source code, documentation, and diagram files organised in the agreed folder structure. Meaningful commits reflect actual work by each team member.
- **Trello board:** Cards for each deliverable with assigned owner, priority, due date, and status. Board columns track task progress from Backlog to Done.
- **Git commit history:** Shows incremental development across iterations, matching the planned schedule.

### 6.4 Repository Structure

```
/requirements/     — problem statement, requirements, assumptions, ethics
/planning/         — WBS, schedule, task allocation, milestones, risk register
/diagrams/         — DFD 0/1/2, data dictionary, sequence, architecture diagrams
/app/              — FastAPI application, templates, static files
/tests/            — pytest test suite
/report/           — final report
/presentation/     — slides and demo checklist
```

---

## 7. Ethics & Professional Considerations

### 7.1 Ethics and Risk Summary

| Area | Key Issue | Mitigation |
|---|---|---|
| Privacy & Consent | Assignment data could reveal academic patterns | Minimum data collected; demo data only; local storage only |
| Security | Invalid input, SQL injection, XSS, credential exposure | Parameterised queries (SQLAlchemy), Pydantic validation, Jinja2 auto-escaping, .gitignore |
| Accessibility & Fairness | Exclusion of users with disabilities | Semantic HTML, ARIA labels, keyboard navigation, skip link, WCAG AA contrast |
| Intellectual Property | Using code without attribution | Only permissive-licensed libraries; all cited in requirements.txt and report |
| Accuracy & Safety | Incorrect overdue logic misleading students | Precise rule defined and documented; exhaustive test coverage |
| Transparency & Accountability | Hidden limitations; unfair credit | Assumptions and limitations documented; meaningful Git commits; honest Trello board |

### 7.2 Security Measures

| Threat | OWASP Category | Mitigation |
|---|---|---|
| SQL Injection | A03:2021 Injection | SQLAlchemy ORM with parameterised queries |
| XSS | A03:2021 Injection | Jinja2 auto-escaping |
| Missing Input Validation | A03:2021 Injection | Pydantic schema validation |
| Credential Exposure | A07:2021 Auth Failures | No credentials in codebase; .gitignore |
| Broken Access Control | A01:2021 | Single-user local app; no access control needed |

### 7.3 Accessibility

All form inputs have associated `<label>` elements. ARIA attributes are used on all interactive elements. A "Skip to main content" link is provided. Focus-visible outlines are styled in CSS. Text colour contrast meets WCAG AA (4.5:1 minimum).

### 7.4 Professional Conduct

1. Every team member contributes genuine work and can explain their submitted portion.
2. Commit history is not manufactured. Test results are not falsified.
3. AI-generated material is reviewed, understood, and validated by the team.
4. No code or diagrams are copied without proper attribution.
5. Only fictional data is used throughout.

**Full ethics document:** See `requirements/ethics_and_responsibilities.md`

---

## 8. Conclusion & References

### 8.1 Summary

TaskTrack successfully meets all nine functional requirements and six non-functional requirements defined at the start of the project. The application allows a student to create, view, edit, delete, and complete academic assignments with proper validation, overdue detection, and data persistence.

The iterative development process model enabled the team to build progressively, catching and fixing issues between iterations. All design diagrams (DFD Level 0/1/2, sequence diagram, architecture diagram) accurately reflect the implemented system with consistent terminology across code, diagrams, and documentation.

### 8.2 Limitations

- Single-user, local deployment only
- No authentication or multi-user support
- SQLite single-writer constraint
- No caching or performance optimisation for large datasets
- No email reminders or push notifications

### 8.3 Lessons Learned

1. Building the application before creating diagrams ensured accuracy and consistency.
2. Writing tests early caught validation and overdue logic edge cases.
3. Using a shared Trello board and Git repository kept the team aligned.
4. Keeping scope deliberately small prevented feature creep and allowed the team to focus on quality.

### 8.4 References

| Library | Version | Licence | Purpose |
|---|---|---|---|
| FastAPI | 0.115.* | MIT | Web framework |
| Uvicorn | 0.34.* | BSD | ASGI server |
| SQLAlchemy | 2.0.* | MIT | ORM / database access |
| Pydantic | 2.10.* | MIT | Request validation |
| Jinja2 | 3.1.* | BSD | HTML templates |
| python-multipart | 0.0.* | Apache 2.0 | Form data parsing |
| aiosqlite | 0.21.* | MIT | Async SQLite support |
| pytest | 8.3.* | MIT | Test framework |
| httpx | 0.28.* | BSD | HTTP client for testing |

*(Update version numbers to match your actual `requirements.txt` before submission.)*

---

*End of Report*
