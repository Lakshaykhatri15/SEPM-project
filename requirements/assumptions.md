# Assumptions and Constraints

## Assumptions

1. **Single user:** The application serves one student at a time on a local machine. No concurrent multi-user access is expected.
2. **Demo data only:** All data entered during development and demonstration is fictional. No real student credentials or sensitive personal information will be collected or stored.
3. **Modern browser available:** The end user has access to a recent version of Chrome, Firefox, Safari, or Edge with JavaScript enabled.
4. **Python environment:** Python 3.10 or later and pip are installed on the machine used for development and demonstration.
5. **Local deployment:** The application runs locally using Uvicorn. Cloud or hosted deployment is not required unless the instructor specifies otherwise.
6. **SQLite sufficiency:** A single SQLite database file is adequate for the expected data volume (fewer than a few hundred assignments).
7. **No authentication required:** Since the application is single-user and local, login/registration is not implemented. The student accesses the application directly.

## Constraints

1. **Scope limit:** Only the features listed in the functional requirements (FR-01 through FR-09) will be implemented. No additional features will be added.
2. **Technology stack:** The backend must use Python FastAPI with SQLAlchemy and SQLite. The frontend uses HTML, CSS, and vanilla JavaScript with Jinja2 templates.
3. **Time constraint:** The project must be completed within the CCA timeline set by the course instructor.
4. **Team size:** Work is divided among team members as defined in the project plan. Every member must contribute and be able to explain their work.
5. **Assessment focus:** The project is assessed on software engineering process and evidence (documentation, diagrams, planning, collaboration), not only on the working application.
