# Non-Functional Requirements

| ID | Category | Requirement | Measurable Criteria |
|---|---|---|---|
| NFR-01 | Usability | Forms and status labels should be understandable without training. | A new user can create an assignment within 60 seconds without instructions. Field labels, button text, and status indicators are self-explanatory. |
| NFR-02 | Reliability | Valid changes should be saved and visible after refresh or restart. | Creating, editing, or deleting an assignment persists across page refresh and application restart with zero data loss for valid operations. |
| NFR-03 | Maintainability | Keep UI, application logic, and database access reasonably separated. | Code is organised into distinct layers: templates (UI), FastAPI routes and Pydantic schemas (application logic), and SQLAlchemy models with CRUD functions (data access). |
| NFR-04 | Security / Privacy | Use sample data only; validate inputs; do not commit secrets or personal information. | All database queries use parameterised statements (SQLAlchemy ORM). No .env files, API keys, or personal data are committed to the repository. Only demo/fictional data is used. |
| NFR-05 | Accessibility | Use readable contrast, labels for form fields, and keyboard-operable controls. | All form inputs have associated `<label>` elements. Text meets WCAG AA contrast ratio (4.5:1 for body text). All interactive elements are reachable via keyboard Tab navigation. |
| NFR-06 | Performance | The local demonstration should work smoothly for a small student-sized list of assignments. | The page loads and displays up to 100 assignments within 2 seconds on a standard local machine. |
