# Milestones & Dependencies

## Milestones

| ID | Milestone | Criteria | Target |
|---|---|---|---|
| M1 | Requirements Frozen | Problem statement, FR-01–FR-09, NFR-01–NFR-06, assumptions finalised and reviewed by team | Day 1 |
| M2 | Planning Complete | Process model, WBS, schedule, task allocation, milestones, and risk register documented | Day 2 |
| M3 | Backend MVP | All 6 API endpoints working (POST, GET list, GET single, PUT, DELETE, PATCH status); database persists data; API tests pass | Day 3 |
| M4 | Frontend MVP | HTML pages render; create, edit, delete, toggle workflows work end-to-end in the browser; validation shows errors | Day 4 |
| M5 | Feature Complete | Status toggle, overdue detection, filtering, and persistence all working and tested | Day 4 |
| M6 | Diagrams Complete | DFD 0/1/2, data dictionary, sequence diagram, state explanation, architecture diagram done and cross-checked | Day 6 |
| M7 | Report Draft | All report sections written, cover page done | Day 6 |
| M8 | Submission Ready | Acceptance checklist passed, presentation rehearsed, final commit tagged | Day 7 |

## Dependency Map

```
M1 (Requirements Frozen)
├──► M2 (Planning Complete)
├──► M3 (Backend MVP)
│    └──► M4 (Frontend MVP)
│         └──► M5 (Feature Complete)
│              └──► M6 (Diagrams Complete)
│                   └──► M7 (Report Draft)
│                        └──► M8 (Submission Ready)
└──► Ethics work (can start after M1, feeds into M7)
```

## Key Dependencies

| Task | Depends On | Reason |
|---|---|---|
| Backend implementation (1.4) | Requirements frozen (M1) | Cannot build without agreed scope |
| Frontend implementation (1.5) | API endpoints (M3) | Templates call API for create/edit/delete |
| Status & overdue logic (1.6) | Backend MVP (M3) | Needs CRUD and status fields working |
| DFD diagrams (1.7.1–1.7.3) | Backend MVP (M3) | Diagrams should reflect actual implementation |
| Data dictionary (1.7.4) | DFD Level 1 & 2 | Dictionary defines the flows and stores shown in DFDs |
| Sequence diagram (1.7.5) | Backend MVP (M3) | Sequence shows request flow through actual code |
| Architecture diagram (1.7.7) | Backend + Frontend MVP | Shows all layers of the working system |
| Report (1.9) | Diagrams complete (M6), ethics (1.8) | Report assembles all prior deliverables |
| Presentation (1.9.10) | Report draft (M7) | Slides summarise the report content |
| Submission (1.10.5) | Acceptance checklist passed (M8) | Cannot submit without passing all checks |
