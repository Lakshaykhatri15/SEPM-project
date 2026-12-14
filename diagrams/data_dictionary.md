# Data Dictionary — TaskTrack

This data dictionary defines all data flows, data stores, and data elements used in the DFD Level 0, Level 1, and Level 2 diagrams. All names match the terminology used in the code, diagrams, and report.

---

## 1. Data Flows

| Flow Name | Source | Destination | Description | Composition |
|---|---|---|---|---|
| Assignment Data | Student | 3.0 Validate Input | Data submitted by the student when creating or editing an assignment | title + subject + due_date + description (optional) |
| Validated Assignment Data | 3.0 Validate Input | 1.0 Manage Assignment | Assignment data that has passed all validation checks | title + subject + due_date + description (optional) |
| Validated New Assignment Data | 3.0 Validate Input | 1.1 Create Assignment | Validated data for a new assignment | title + subject + due_date + description (optional) |
| Validated Updated Assignment Data | 3.0 Validate Input | 1.2 Edit Assignment | Validated data for updating an existing assignment | title (optional) + subject (optional) + due_date (optional) + description (optional) + status (optional) |
| Delete Request | Student | 1.3 Delete Assignment | Request to remove a specific assignment | assignment_id |
| Status Change Request | Student | 1.4 Change Status | Request to toggle an assignment's status | assignment_id |
| Filter Request | Student | 2.0 Display Assignments | Request to filter the displayed list by status | status_filter = {"All" \| "Pending" \| "Completed"} |
| Search Request | Student | 2.0 Display Assignments | Free-text search query matching title or subject | search_query |
| Subject Filter Request | Student | 2.0 Display Assignments | Request to filter by a specific subject | subject_filter |
| Sort Request | Student | 2.0 Display Assignments | Request to sort by a column in a given direction | sort_by + sort_dir |
| Health Check Request | External System | 0.0 TaskTrack System | Readiness probe from monitoring or CI | — |
| Health Check Response | 0.0 TaskTrack System | External System | JSON status indicating the application is running | {"status": "ok"} |
| New Assignment Record | 1.1 Create Assignment | D1 Assignment Data Store | A complete new record to be inserted | id + title + subject + due_date + description + status + created_at |
| Updated Assignment Record | 1.2 Edit Assignment | D1 Assignment Data Store | Modified fields for an existing record | assignment_id + changed fields |
| Assignment Record | D1 Assignment Data Store | 1.0 / 1.1–1.4 / 2.0 | A single assignment record retrieved from storage | id + title + subject + description + due_date + status + created_at |
| Assignment Records | D1 Assignment Data Store | 2.0 Display Assignments | Collection of assignment records, optionally filtered | {Assignment Record} |
| Assignment List | 2.0 Display Assignments | Student | Formatted list of assignments with computed overdue indicators | {title + subject + due_date + status + is_overdue} |
| Validation Error | 3.0 Validate Input | Student | Error message(s) when input is invalid | {field + message} |
| Confirmation Message | 1.0 Manage Assignment | Student | Success confirmation after create, edit, delete, or status change | operation_result |

---

## 2. Data Store

| Store ID | Name | Description | Contents |
|---|---|---|---|
| D1 | Assignment Data Store | SQLite database table `assignments` storing all assignment records persistently | {Assignment Record} = collection of records, each containing: id + title + subject + description + due_date + status + created_at |

---

## 3. Data Elements

| Element | Type | Length / Format | Required | Rules / Constraints |
|---|---|---|---|---|
| id | INTEGER | Auto-generated | System-generated | Primary key; unique; auto-incremented by SQLite |
| title | TEXT | 1–200 characters | Yes | Cannot be empty or whitespace-only; stripped of leading/trailing whitespace before storage |
| subject | TEXT | 1–100 characters | Yes | Cannot be empty or whitespace-only; stripped of leading/trailing whitespace before storage |
| description | TEXT | Unlimited | No | Optional; if empty or whitespace-only, stored as NULL |
| due_date | DATE | YYYY-MM-DD | Yes | Must be a valid calendar date in ISO 8601 format; must not be more than 2 years in the past |
| status | TEXT | "Pending" or "Completed" | Yes | Default: "Pending" on creation; only two allowed values enforced by CHECK constraint; toggled via status change request |
| created_at | DATETIME | ISO 8601 timestamp | System-generated | Automatically set to current UTC timestamp when the record is created; not modifiable by the student |
| is_overdue | BOOLEAN (computed) | true / false | Computed | NOT stored in the database; computed at display time as: `due_date < today AND status ≠ "Completed"`; due today is NOT overdue |
| is_due_soon | BOOLEAN (computed) | true / false | Computed | NOT stored in the database; computed at display time in JavaScript as: `due_date` is within 3 days from today AND status is Pending. Shown as a relative date hint (e.g. "Due tomorrow", "Due in 2 days") |
| assignment_id | INTEGER | Positive integer | Yes (for edit/delete/status) | References the `id` field of an existing assignment record |
| status_filter | TEXT | "All", "Pending", or "Completed" | No | Used in display requests; "All" or absent means no filtering; invalid values are ignored (all records returned) |
| search_query | TEXT | Variable | No | Free-text search term; matched case-insensitively against title and subject using SQL LIKE |
| subject_filter | TEXT | Variable | No | Exact subject name; only assignments with this subject are returned |
| sort_by | TEXT | "title", "subject", "due_date", or "status" | No | Column to sort by; defaults to "due_date"; unrecognised values fall back to "due_date" |
| sort_dir | TEXT | "asc" or "desc" | No | Sort direction; defaults to "asc" |
| field | TEXT | Variable | Part of error | The name of the input field that failed validation (e.g., "title", "due_date") |
| message | TEXT | Variable | Part of error | Human-readable description of the validation failure |

---

## 4. Consistency Cross-Reference

| DFD Element | Code Equivalent | Database Column | Report Section |
|---|---|---|---|
| Assignment Data (flow) | `AssignmentCreate` schema | — | FR-01 |
| Validated Assignment Data (flow) | Pydantic-validated input | — | FR-09 |
| D1 Assignment Data Store | `assignments` table | All columns | FR-02 |
| title (element) | `Assignment.title` | `title TEXT NOT NULL` | FR-01 |
| subject (element) | `Assignment.subject` | `subject TEXT NOT NULL` | FR-01 |
| due_date (element) | `Assignment.due_date` | `due_date DATE NOT NULL` | FR-01, FR-08 |
| status (element) | `Assignment.status` | `status TEXT NOT NULL CHECK(...)` | FR-06 |
| is_overdue (computed) | `crud.is_overdue()` | Not stored | FR-08 |
| Filter Request (flow) | `?status=` query parameter | — | FR-07 |
| Search Request (flow) | `?search=` query parameter | — | UI polish (Phase 16) |
| Subject Filter Request (flow) | `?subject=` query parameter | — | UI polish (Phase 16) |
| Sort Request (flow) | `?sort=` + `?dir=` query parameters | — | UI polish (Phase 16) |
| Delete Request (flow) | `DELETE /assignments/{id}` | — | FR-05 |
| Status Change Request (flow) | `PATCH /assignments/{id}/status` | — | FR-06 |
| Validation Error (flow) | `422` response with `{field, message}` | — | FR-09 |
| is_due_soon (computed) | JavaScript in `app.js` | Not stored | UI polish (Phase 16) |
| Health Check (flow) | `GET /health` | — | NFR (operational readiness) |
