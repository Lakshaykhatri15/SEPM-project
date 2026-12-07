# Risk Register

| ID | Risk | Likelihood | Impact | Severity | Mitigation Strategy | Owner | Contingency |
|---|---|---|---|---|---|---|---|
| R1 | A team member is unavailable during a critical phase | Medium | High | High | Ensure every member understands the full project, not just their own tasks. Keep all work in the shared GitHub repo so others can continue. | All | Redistribute tasks among remaining members; pair on critical items early so knowledge is shared. |
| R2 | Scope creep — team adds features beyond the 9 FRs | Medium | Medium | Medium | Freeze requirements at M1. Refer to the out-of-scope list in the spec before starting any new work. Use Trello to track only agreed tasks. | All | Remove unapproved features immediately; revert commits if necessary. |
| R3 | Database corruption or data loss during development | Low | High | Medium | Use Git for all code. Keep the database file in .gitignore (regenerated on startup). Use sample data only — no irreplaceable records. | Member B | Re-run the app to recreate the database; re-enter sample data (< 5 min). |
| R4 | Inconsistent terminology across code, diagrams, and report | Medium | Medium | Medium | Define key terms (title, subject, due_date, status, Pending, Completed, overdue) in the data dictionary. Cross-check all diagrams against code and report at M6. | Member C / D | Run a consistency review as a dedicated task before the report is finalised. |
| R5 | Merge conflicts in the GitHub repository | Medium | Low | Low | Each member works on separate files/folders where possible. Pull before pushing. Use short-lived branches and merge frequently. | All | Resolve conflicts together in a call; use `git diff` to identify conflicting changes. |
| R6 | Overdue logic is incorrect for edge cases | Medium | High | High | Define overdue rule clearly: `due_date < today AND status != Completed`. Write explicit test cases for: due yesterday + Pending, due today + Pending, due yesterday + Completed, due tomorrow + Pending. | Member B | Fix logic and re-run tests; update the state transition explanation if the rule changes. |
| R7 | Presentation time is insufficient to cover all deliverables | Low | Medium | Low | Prepare a demo script and checklist. Assign each member a timed section. Rehearse at least once before submission. | All | Cut low-priority slides; focus on live demo, key diagrams, and board/repo evidence. |
| R8 | FastAPI or dependency version breaks something | Low | Medium | Low | Pin versions in requirements.txt. Test on a clean virtual environment before submission. | Member B | Roll back to the last working requirements.txt; reinstall in a fresh venv. |
| R9 | Accidentally committing secrets or personal data | Low | High | Medium | Use .gitignore for .env and database files. Use only fictional/demo data. Review `git status` before every commit. Never hardcode API keys or passwords. | All | Remove the commit with `git rebase` or `git filter-branch`; rotate any exposed credentials immediately. |
| R10 | Diagrams do not match the actual implementation | Medium | Medium | Medium | Build the application (Iterations 1–3) before creating diagrams (Iteration 4). Use the same field names and process names in both code and diagrams. | Member C | Update diagrams to match code; never change working code to match a diagram. |

## Risk Matrix

```
              │  Low Impact  │  Medium Impact  │  High Impact
──────────────┼──────────────┼─────────────────┼──────────────
High          │              │                 │
Likelihood    │              │                 │
──────────────┼──────────────┼─────────────────┼──────────────
Medium        │  R5          │  R2, R4, R10    │  R1, R6
Likelihood    │              │                 │
──────────────┼──────────────┼─────────────────┼──────────────
Low           │  R7          │  R8             │  R3, R9
Likelihood    │              │                 │
```
