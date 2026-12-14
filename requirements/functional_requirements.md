# Functional Requirements

| ID | Requirement | Priority | Acceptance Criteria |
|---|---|---|---|
| FR-01 | The system shall allow a student to create an assignment with a title, subject, and due date. | Must | A new assignment record is saved with the provided title, subject, due date, and default status "Pending". An optional description may also be provided. |
| FR-02 | The system shall save assignment data persistently in SQLite. | Must | After creating or editing an assignment, restarting the application and reloading the page shows the saved data unchanged. |
| FR-03 | The system shall display the saved assignment list and each assignment's status. | Must | The home page shows a table/list of all assignments with title, subject, due date, and status columns. |
| FR-04 | The system shall allow a student to edit an assignment. | Must | Clicking "Edit" opens a pre-filled form. Submitting valid changes updates the record and the list reflects the changes. |
| FR-05 | The system shall allow a student to delete an assignment after confirmation. | Must | Clicking "Delete" shows a confirmation dialog. Confirming removes the record from the database and the list. Cancelling leaves the record unchanged. |
| FR-06 | The system shall allow status changes between Pending and Completed. | Must | A toggle button switches the status. A Pending assignment becomes Completed and vice versa. The change is saved immediately. |
| FR-07 | The system shall filter assignments by status. | Should | Filter buttons for All, Pending, and Completed are available. Selecting a filter shows only matching assignments. |
| FR-08 | The system shall identify an assignment as overdue when its due date is before today and its status is not Completed. | Must | An assignment with a past due date and status "Pending" displays an "OVERDUE" badge and row highlighting. Completed assignments never show as overdue. Assignments due today are not overdue. |
| FR-09 | The system shall validate required fields and show a helpful error for invalid input. | Must | Submitting a form with a missing title, missing subject, or missing/invalid due date is rejected. Due dates more than 2 years in the past are rejected. No record is created or modified. A specific, human-readable error message is displayed. |

---

## UX Enhancements (Phase 16 — Polish)

The following enhancements improve usability without changing the core functional requirements above. They are not new FRs; they are display and interaction improvements:

| Enhancement | Description |
|---|---|
| Search | Free-text search box filters assignments by title or subject (case-insensitive) |
| Subject Filter | Dropdown narrows the list to a specific subject |
| Sortable Columns | Click table headers to sort by title, subject, due date, or status |
| Due-Soon Indicator | Relative date hint ("Due tomorrow", "Due in 2 days") computed client-side — a display property, not a status |
| Dark Mode | Automatic system preference detection via `prefers-color-scheme` |
| Dialog Confirmation | Accessible `<dialog>` element replaces browser `confirm()` for delete |
| Toast Notifications | Non-blocking feedback messages for status toggle and delete actions |
| In-Place Toggle | Status toggle updates without full page reload |
| Mobile Layout | Card-based layout on screens below 768px |
| Health Endpoint | `GET /health` returns `{"status": "ok"}` for readiness probes |
| Seed Script | `scripts/seed.py` populates 12 sample assignments for demos |
