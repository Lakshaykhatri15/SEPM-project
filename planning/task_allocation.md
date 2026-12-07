# Task Allocation & Schedule

> **Note:** Adjust owners (Member A–D) to match actual team members. Dates below are examples — replace with your real deadlines.

## Task Table

| # | Task (WBS Ref) | Owner | Estimated Duration | Depends On | Target Completion |
|---|---|---|---|---|---|
| 1 | Define problem statement, scope, stakeholders (1.1.1–1.1.3) | Member A | 30 min | — | Day 1 |
| 2 | Set up GitHub repo & folder structure (1.1.4) | Member B | 20 min | — | Day 1 |
| 3 | Set up Trello board with cards (1.1.5) | Member C | 30 min | — | Day 1 |
| 4 | Install tools & configure environment (1.1.6) | Member B | 20 min | #2 | Day 1 |
| 5 | Write functional requirements FR-01–FR-09 (1.2.1) | Member A | 45 min | #1 | Day 1 |
| 6 | Write non-functional requirements NFR-01–NFR-06 (1.2.2) | Member A | 30 min | #1 | Day 1 |
| 7 | Review & finalise requirements (1.2.3) | All | 20 min | #5, #6 | Day 1 |
| 8 | Select & justify process model, create diagram (1.3.1–1.3.2) | Member C | 45 min | #7 | Day 2 |
| 9 | Create WBS (1.3.3) | Member C | 30 min | #7 | Day 2 |
| 10 | Define schedule, milestones, dependencies (1.3.4–1.3.5) | Member C | 30 min | #9 | Day 2 |
| 11 | Create risk register (1.3.6) | Member D | 30 min | #7 | Day 2 |
| 12 | Design & implement database layer (1.4.1–1.4.2) | Member B | 45 min | #4, #7 | Day 2 |
| 13 | Implement Pydantic schemas (1.4.3) | Member B | 20 min | #12 | Day 2 |
| 14 | Implement CRUD functions (1.4.4) | Member B | 30 min | #12, #13 | Day 2 |
| 15 | Implement FastAPI endpoints (1.4.5) | Member B | 45 min | #14 | Day 3 |
| 16 | Test API endpoints (1.4.6) | Member A / B | 30 min | #15 | Day 3 |
| 17 | Review & refine backend (1.4.7) | All | 20 min | #16 | Day 3 |
| 18 | Create HTML templates & CSS (1.5.1–1.5.4) | Member A | 1–1.5 h | #15 | Day 3 |
| 19 | Write JavaScript (form submit, delete, toggle) (1.5.5) | Member A | 45 min | #18 | Day 3 |
| 20 | Implement server-side & client-side validation (1.5.6–1.5.7) | Member B | 30 min | #15, #18 | Day 3 |
| 21 | Test full create/edit/delete workflow (1.5.8) | Member A / B | 30 min | #19, #20 | Day 4 |
| 22 | Review & refine frontend (1.5.9) | All | 20 min | #21 | Day 4 |
| 23 | Implement status toggle & overdue logic (1.6.1–1.6.3) | Member B | 45 min | #17 | Day 4 |
| 24 | Implement filter by status (1.6.4) | Member A | 20 min | #18, #23 | Day 4 |
| 25 | Test all status/date combinations & persistence (1.6.5–1.6.6) | Member A / B | 30 min | #23, #24 | Day 4 |
| 26 | Review & refine status logic (1.6.7) | All | 15 min | #25 | Day 4 |
| 27 | Create DFD Level 0 (1.7.1) | Member C | 30 min | #17 | Day 5 |
| 28 | Create DFD Level 1 (1.7.2) | Member C | 45 min | #27 | Day 5 |
| 29 | Create DFD Level 2 — Manage Assignment (1.7.3) | Member C | 45 min | #28 | Day 5 |
| 30 | Write data dictionary (1.7.4) | Member D | 45 min | #28, #29 | Day 5 |
| 31 | Create sequence diagram (1.7.5) | Member D | 45 min | #17 | Day 5 |
| 32 | Write state transition explanation (1.7.6) | Member D | 20 min | #23 | Day 5 |
| 33 | Create architecture diagram (1.7.7) | Member C | 30 min | #17, #22 | Day 5 |
| 34 | Cross-check diagram consistency (1.7.8) | Member C / D | 30 min | #27–#33 | Day 6 |
| 35 | Write ethics & risk table (1.8.1–1.8.3) | Member D | 45 min | #7 | Day 5 |
| 36 | Write report sections 1–4 (1.9.1–1.9.4) | Member A | 1.5 h | #7, #8, #10 | Day 6 |
| 37 | Write report sections 5–6 (1.9.5–1.9.6) | Member C | 1 h | #34 | Day 6 |
| 38 | Write report sections 7–8 (1.9.7–1.9.8) | Member D | 45 min | #35 | Day 6 |
| 39 | Create cover page (1.9.9) | Member A | 15 min | #36 | Day 6 |
| 40 | Build presentation slides (1.9.10) | Shared | 1–1.5 h | #36, #37, #38 | Day 7 |
| 41 | Prepare demo checklist & script (1.9.11) | Member B | 20 min | #26 | Day 7 |
| 42 | Run full acceptance checklist (1.10.1) | All | 30 min | #26, #34, #38 | Day 7 |
| 43 | Fix any gaps found (1.10.2) | All | 30 min | #42 | Day 7 |
| 44 | Rehearse presentation (1.10.3) | All | 45 min | #40, #41, #43 | Day 7 |
| 45 | Final commit, tag release, submit (1.10.4–1.10.5) | Member B | 15 min | #44 | Day 7 |

## Effort Summary by Member

| Member | Primary Responsibilities | Estimated Total |
|---|---|---|
| Member A | Requirements, frontend templates/CSS, report sections 1–4, cover page | ~5.5 h |
| Member B | Repo setup, backend (database, CRUD, API), JS, validation, testing, final submission | ~6 h |
| Member C | Trello board, process model, WBS/schedule, DFD diagrams, architecture, report sections 5–6 | ~6 h |
| Member D | Risk register, data dictionary, sequence diagram, state transition, ethics, report sections 7–8 | ~5 h |
| Shared | Requirements review, iteration reviews, slides, acceptance checklist, rehearsal | ~4 h |
