# State Transition — Assignment Status

## Status Values

An assignment has exactly one **status** at any time:

| Status | Meaning |
|---|---|
| **Pending** | The assignment has not been completed. This is the default on creation. |
| **Completed** | The student has marked the assignment as finished. |

There are no other status values. The database enforces this with a `CHECK` constraint: `status IN ('Pending', 'Completed')`.

## State Transition Diagram

```
                    ┌─────────────────────┐
                    │                     │
    ┌───────────────▼──────────────┐      │
    │                              │      │
    │          PENDING             │      │
    │                              │      │
    │  (default on creation)       │      │
    │                              │      │
    └──────────────┬───────────────┘      │
                   │                      │
                   │  Toggle Status       │  Toggle Status
                   │  (PATCH /status)     │  (PATCH /status)
                   │                      │
    ┌──────────────▼───────────────┐      │
    │                              │      │
    │         COMPLETED            │      │
    │                              │      │
    │                              ├──────┘
    │                              │
    └──────────────────────────────┘
```

## PlantUML State Diagram

```plantuml
@startuml
[*] --> Pending : Create Assignment
Pending --> Completed : Toggle Status\n(PATCH /assignments/{id}/status\nor PUT with status="Completed")
Completed --> Pending : Toggle Status\n(PATCH /assignments/{id}/status\nor PUT with status="Pending")
@enduml
```

## Transitions

| From | To | Trigger | API Endpoint |
|---|---|---|---|
| *(new)* | Pending | Student creates an assignment | `POST /assignments` |
| Pending | Completed | Student clicks "Complete" or sends status change | `PATCH /assignments/{id}/status` or `PUT /assignments/{id}` with `status: "Completed"` |
| Completed | Pending | Student clicks "Reopen" or sends status change | `PATCH /assignments/{id}/status` or `PUT /assignments/{id}` with `status: "Pending"` |

## Overdue and Due-Soon Are NOT Statuses

**Overdue and due-soon are computed display properties, not states.** Neither is stored in the database.

The overdue rule:

```
is_overdue = (due_date < today) AND (status ≠ "Completed")
```

| Condition | is_overdue |
|---|---|
| due_date is yesterday, status is Pending | **True** |
| due_date is last week, status is Pending | **True** |
| due_date is today, status is Pending | **False** (due today is not past due) |
| due_date is tomorrow, status is Pending | **False** |
| due_date is yesterday, status is Completed | **False** (completed assignments are never overdue) |
| due_date is today, status is Completed | **False** |

### Key behaviours:

1. **Completing an overdue assignment** immediately removes the overdue indicator — the status changes to Completed, and `status ≠ "Completed"` is no longer true.

2. **Reopening a past-due assignment** immediately restores the overdue indicator — the status returns to Pending, and if the due date is in the past, both conditions are met.

3. **Editing the due date** to a future date on a Pending assignment immediately clears the overdue indicator — `due_date < today` is no longer true.

4. **Overdue is recomputed on every request** — it is calculated in `crud.is_overdue()` and included in the API response and HTML display. No background process or scheduler is needed.

## Due-Soon Indicator

**Due-soon is also a computed display property**, calculated client-side in JavaScript. It applies when:

```
due_date is within 3 days from today AND status = "Pending"
```

It is displayed as a relative date hint below the due date (e.g. "Due today", "Due tomorrow", "Due in 2 days"). Like overdue, it is never stored in the database and does not affect the assignment's status.

| Condition | Display |
|---|---|
| due_date is today, status is Pending | "Due today" (warning colour) |
| due_date is tomorrow, status is Pending | "Due tomorrow" (warning colour) |
| due_date is in 2–3 days, status is Pending | "Due in N days" (warning colour) |
| due_date is in 4–7 days, status is Pending | "Due in N days" (muted) |
| due_date is in the past, status is Pending | "N days overdue" (danger colour) |
| status is Completed | No relative date shown |
