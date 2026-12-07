# Work Breakdown Structure (WBS)

## WBS Diagram

```
1.0 TaskTrack Project
│
├── 1.1 Project Initiation
│   ├── 1.1.1 Define problem statement & objectives
│   ├── 1.1.2 Identify stakeholders & scope
│   ├── 1.1.3 Document assumptions & constraints
│   ├── 1.1.4 Set up GitHub repository & folder structure
│   ├── 1.1.5 Set up Trello board with columns & cards
│   └── 1.1.6 Install tools & configure environment
│
├── 1.2 Requirements
│   ├── 1.2.1 Write functional requirements (FR-01 to FR-09)
│   ├── 1.2.2 Write non-functional requirements (NFR-01 to NFR-06)
│   └── 1.2.3 Review & finalise requirements documents
│
├── 1.3 Process Model & Planning
│   ├── 1.3.1 Select & justify iterative process model
│   ├── 1.3.2 Create process model diagram
│   ├── 1.3.3 Create WBS
│   ├── 1.3.4 Define task allocation & schedule
│   ├── 1.3.5 Identify milestones & dependencies
│   └── 1.3.6 Create risk register
│
├── 1.4 Iteration 1 — Core Backend
│   ├── 1.4.1 Design database schema (SQLite + SQLAlchemy)
│   ├── 1.4.2 Implement database layer (models, engine, session)
│   ├── 1.4.3 Implement Pydantic schemas (create, update, response)
│   ├── 1.4.4 Implement CRUD functions
│   ├── 1.4.5 Implement FastAPI endpoints (POST, GET, PUT, DELETE, PATCH)
│   ├── 1.4.6 Test all API endpoints
│   └── 1.4.7 Review & refine backend
│
├── 1.5 Iteration 2 — Frontend & Validation
│   ├── 1.5.1 Create base HTML template & navigation
│   ├── 1.5.2 Create assignment list page (index)
│   ├── 1.5.3 Create assignment form page (new & edit)
│   ├── 1.5.4 Write CSS styling (layout, colours, responsive)
│   ├── 1.5.5 Write JavaScript (form submission, delete confirmation)
│   ├── 1.5.6 Implement server-side validation & error messages
│   ├── 1.5.7 Implement client-side required-field checks
│   ├── 1.5.8 Test create/edit/delete workflow end-to-end
│   └── 1.5.9 Review & refine frontend
│
├── 1.6 Iteration 3 — Status & Overdue Logic
│   ├── 1.6.1 Implement status toggle (Pending ↔ Completed)
│   ├── 1.6.2 Implement overdue detection logic
│   ├── 1.6.3 Implement overdue visual indicators (badge, row highlight)
│   ├── 1.6.4 Implement filter by status (All / Pending / Completed)
│   ├── 1.6.5 Test all date/status combinations
│   ├── 1.6.6 Test data persistence across restart
│   └── 1.6.7 Review & refine status logic
│
├── 1.7 Iteration 4 — Design Diagrams
│   ├── 1.7.1 Create DFD Level 0
│   ├── 1.7.2 Create DFD Level 1
│   ├── 1.7.3 Create DFD Level 2 (Manage Assignment)
│   ├── 1.7.4 Write data dictionary
│   ├── 1.7.5 Create sequence diagram (normal + error flow)
│   ├── 1.7.6 Create state transition explanation
│   ├── 1.7.7 Create architecture diagram
│   └── 1.7.8 Cross-check all diagram names & flows for consistency
│
├── 1.8 Ethics & Professional Responsibilities
│   ├── 1.8.1 Identify ethical issues & potential impacts
│   ├── 1.8.2 Document mitigations for each issue
│   └── 1.8.3 Review ethics table against CCA guidelines
│
├── 1.9 Report & Presentation
│   ├── 1.9.1 Write report — Introduction
│   ├── 1.9.2 Write report — Requirements section
│   ├── 1.9.3 Write report — Process Model section
│   ├── 1.9.4 Write report — Project Plan section
│   ├── 1.9.5 Write report — Software Design section
│   ├── 1.9.6 Write report — Tools & Collaboration section
│   ├── 1.9.7 Write report — Ethics section
│   ├── 1.9.8 Write report — Conclusion & References
│   ├── 1.9.9 Create cover page
│   ├── 1.9.10 Build presentation slides
│   └── 1.9.11 Prepare demo checklist & script
│
└── 1.10 Integration & Submission
    ├── 1.10.1 Run full acceptance checklist
    ├── 1.10.2 Fix any gaps or issues found
    ├── 1.10.3 Rehearse presentation (all members speak)
    ├── 1.10.4 Final commit & tag release
    └── 1.10.5 Submit deliverables
```

## WBS Dictionary (Summary)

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
