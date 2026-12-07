# TaskTrack

A small web application that lets students record academic assignments, set due dates, view assignments, change completion status, and identify overdue work.

## Technology Stack

- **Frontend:** HTML, CSS, JavaScript
- **Backend:** Python FastAPI
- **Database:** SQLite (via SQLAlchemy)
- **Templates:** Jinja2
- **Testing:** pytest + httpx

## Setup

```bash
# Create and activate virtual environment
python3 -m venv venv
source venv/bin/activate    # macOS/Linux
venv\Scripts\activate       # Windows

# Install dependencies
pip install -r requirements.txt

# Run the application
uvicorn app.main:app --reload
```

Open **http://127.0.0.1:8000** in your browser.

## Features

- Create assignments with title, subject, optional description, and due date
- View all assignments in a list with status indicators
- Edit and delete assignments (with confirmation)
- Toggle status between Pending and Completed
- Filter assignments by status
- Overdue assignments are highlighted automatically
- Input validation with clear error messages
- Data persists in SQLite after restart

## Project Structure

```
/requirements/     — problem statement, requirements, assumptions
/planning/         — WBS, schedule, task allocation, milestones, risk register
/diagrams/         — DFD 0/1/2, data dictionary, sequence, architecture diagrams
/app/              — FastAPI application, templates, static files
/tests/            — pytest test suite
/report/           — final report
/presentation/     — slides and demo checklist
```

## Limitations

- Single-user, local deployment only
- No authentication or multi-user support
- SQLite single-writer constraint
- Uses sample/demo data only — no real student credentials
