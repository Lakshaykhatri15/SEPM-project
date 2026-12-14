# Data Flow Diagrams — TaskTrack

## DFD Level 0 — Context Diagram

**File:** `dfd_level0.puml` / `dfd_level0.drawio`

The Level 0 diagram shows TaskTrack as a single process interacting with one external entity:

- **External Entity:** Student — the sole user of the system
- **Process:** TaskTrack System (Process 0) — the entire application
- **Data Flows:**
  - *Assignment Data* (Student → System): title, subject, due_date, description, status
  - *Assignment List* (System → Student): assignments with status and overdue indicators
  - *Filter / Delete Request* (Student → System): status filter, search query, subject filter, sort parameters, or assignment id
  - *Confirmation / Error Message* (System → Student): operation result or validation error

The context diagram establishes the system boundary: everything inside Process 0 is within scope; the Student is the only external actor.

---

## DFD Level 1 — System Decomposition

**File:** `dfd_level1.puml`

Level 1 decomposes Process 0 into three major processes and one data store:

| Process | Name | Responsibility |
|---|---|---|
| 1.0 | Manage Assignment | Create, edit, delete assignments and change status |
| 2.0 | Display Assignments | Retrieve and format the assignment list with overdue and due-soon indicators, applying optional status filter, search query, subject filter, and sort parameters |
| 3.0 | Validate Input | Check required fields, data types, field lengths, date format, distant-past date rejection, and status values before passing data to Manage Assignment |

| Data Store | Name | Description |
|---|---|---|
| D1 | Assignment Data Store | SQLite `assignments` table — persistent storage for all assignment records |

**Key data flows:**
- Student submits Assignment Data → 3.0 Validate Input → if valid → 1.0 Manage Assignment → D1
- Student submits Delete/Status Request → 1.0 Manage Assignment → D1
- Student submits Filter / Search / Sort Request → 2.0 Display Assignments → reads from D1 → returns Assignment List
- 3.0 Validate Input → returns Validation Error to Student if input is invalid

**Balancing:** All inputs and outputs from Level 0 are preserved. The Student external entity connects to all three processes. D1 is the single data store shared between Manage Assignment and Display Assignments.

---

## DFD Level 2 — Decomposition of Process 1.0 (Manage Assignment)

**File:** `dfd_level2.puml`

Level 2 decomposes Process 1.0 into four sub-processes:

| Process | Name | Input | Output | Description |
|---|---|---|---|---|
| 1.1 | Create Assignment | Validated New Assignment Data | New Assignment Record → D1 | Inserts a new record with status="Pending" and auto-generated created_at |
| 1.2 | Edit Assignment | Validated Updated Assignment Data | Updated Assignment Record → D1 | Modifies specified fields of an existing record |
| 1.3 | Delete Assignment | Delete Request (assignment_id) | Delete operation → D1 | Removes the record from D1 after verification |
| 1.4 | Change Status | Status Change Request (assignment_id) | Status Update → D1 | Toggles status between Pending and Completed |

**Balancing:** The inputs to Level 2 (Validated Assignment Data, Delete Request, Status Change Request) match the inputs to Process 1.0 in Level 1. All outputs (Confirmation Messages, records to D1) are consistent. The data store D1 is the same store shown in Level 1.

**Notes:**
- Process 1.1 sets default status to "Pending" and auto-generates `created_at`
- Process 1.4 only toggles between Pending and Completed; overdue is computed by Process 2.0, not stored
- All four sub-processes read from and/or write to the same D1 data store

---

## Consistency Checklist

- [x] Process names match across Level 0, 1, and 2
- [x] Data flow names are consistent across all levels
- [x] D1 data store uses the same name and contents at Level 1 and Level 2
- [x] All inputs/outputs at Level 1 are balanced against Level 0
- [x] All inputs/outputs at Level 2 are balanced against Process 1.0 in Level 1
- [x] Element names match the data dictionary
- [x] Element names match the code (models.py, schemas.py, crud.py)
- [x] Element names match the functional requirements (FR-01 through FR-09)
