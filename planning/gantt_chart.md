# Gantt Chart — TaskTrack Schedule

> PlantUML source: `gantt_chart.puml`. The text version below is for the report if rendering is unavailable.

## Schedule Overview (7 Working Days)

```
Day 1 (Dec 8)  ████████████████████████████████████████  Initiation & Requirements
Day 2 (Dec 9)  ████████████████████████████████████████  Planning + Backend Start
Day 3 (Dec 10) ████████████████████████████████████████  Backend (schemas, CRUD, API)
Day 4 (Dec 11) ████████████████████████████████████████  API Test + Frontend Build
Day 5 (Dec 12) ████████████████████████████████████████  Frontend Test + Status & Overdue
Day 6 (Dec 13) ████████████████████████████████████████  Diagrams + Ethics
Day 7 (Dec 14) ████████████████████████████████████████  Report Draft + Dictionary + Cross-check
Day 8 (Dec 15) ████████████████████████████████████████  Slides + Checklist + Rehearse + Submit
```

## Detailed Timeline

| Day | Date | Tasks | Milestone |
|---|---|---|---|
| 1 | Dec 8 | Problem statement, scope, stakeholders, GitHub setup, Trello board, FR-01–FR-09, NFR-01–NFR-06 | — |
| 2 | Dec 9 | Review requirements, process model & diagram, WBS, schedule, risk register, database layer | **M1: Requirements Frozen** · **M2: Planning Complete** |
| 3 | Dec 10 | Pydantic schemas, CRUD functions, FastAPI endpoints | — |
| 4 | Dec 11 | Test API endpoints, HTML templates, CSS, JavaScript, input validation | **M3: Backend MVP** |
| 5 | Dec 12 | Test full workflow, status toggle, overdue logic, filter by status, test status/date combos | **M4: Frontend MVP** · **M5: Feature Complete** |
| 6 | Dec 13 | DFD Level 0/1/2, sequence diagram, architecture diagram, ethics & risk section | — |
| 7 | Dec 14 | Data dictionary, cross-check diagrams, report sections 1–8, cover page | **M6: Diagrams Complete** · **M7: Report Draft** |
| 8 | Dec 15 | Presentation slides, acceptance checklist, fix gaps, rehearsal, final commit & submit | **M8: Submission Ready** |

## Critical Path

```
Requirements (Day 1) → Backend (Days 2–4) → Frontend (Days 4–5) → Feature Complete (Day 5) → Diagrams (Days 6–7) → Report (Day 7) → Submit (Day 8)
```

Any delay on the critical path delays the submission date. Diagrams and ethics work can run in parallel with late frontend tasks but must complete before the report.
