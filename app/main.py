from contextlib import asynccontextmanager

from fastapi import Depends, FastAPI, HTTPException, Query, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session

from app import crud
from app.database import Base, engine, get_db
from app.schemas import AssignmentCreate, AssignmentResponse, AssignmentUpdate


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(title="TaskTrack", version="1.0.0", lifespan=lifespan)
app.mount("/static", StaticFiles(directory="app/static"), name="static")
templates = Jinja2Templates(directory="app/templates")


FRIENDLY_MESSAGES = {
    ("title", "missing"): "Title is required.",
    ("title", "string_too_short"): "Title cannot be empty.",
    ("title", "string_too_long"): "Title must be 200 characters or fewer.",
    ("subject", "missing"): "Subject is required.",
    ("subject", "string_too_short"): "Subject cannot be empty.",
    ("subject", "string_too_long"): "Subject must be 100 characters or fewer.",
    ("due_date", "missing"): "Due date is required.",
    ("due_date", "date_from_datetime_parsing"): "Due date must be a valid date in YYYY-MM-DD format.",
    ("due_date", "date_parsing"): "Due date must be a valid date in YYYY-MM-DD format.",
    ("status", "string_pattern_mismatch"): "Status must be either Pending or Completed.",
    ("due_date", "value_error"): "Due date must not be more than 2 years in the past.",
}


@app.exception_handler(404)
async def not_found_handler(request: Request, exc: HTTPException):
    if request.headers.get("accept", "").startswith("text/html"):
        return templates.TemplateResponse(request, "404.html", {"detail": str(exc.detail)}, status_code=404)
    return JSONResponse(status_code=404, content={"detail": exc.detail})


@app.exception_handler(RequestValidationError)
async def validation_error_handler(request: Request, exc: RequestValidationError):
    errors = []
    for err in exc.errors():
        field = err["loc"][-1] if err["loc"] else "unknown"
        err_type = err.get("type", "")
        friendly = FRIENDLY_MESSAGES.get((str(field), err_type))
        message = friendly if friendly else err["msg"]
        errors.append({"field": str(field), "message": message})
    return JSONResponse(status_code=422, content={"detail": errors})


def to_response(assignment) -> dict:
    return {
        "id": assignment.id,
        "title": assignment.title,
        "subject": assignment.subject,
        "description": assignment.description,
        "due_date": assignment.due_date,
        "status": assignment.status,
        "created_at": assignment.created_at,
        "is_overdue": crud.is_overdue(assignment),
    }


# --- HTML Pages ---

@app.get("/", response_class=HTMLResponse)
def home(
    request: Request,
    status: str | None = None,
    search: str | None = Query(None),
    subject: str | None = Query(None),
    sort: str | None = Query(None),
    dir: str | None = Query(None),
    db: Session = Depends(get_db),
):
    assignments = crud.get_assignments(
        db,
        status_filter=status,
        search=search,
        subject_filter=subject,
        sort_by=sort,
        sort_dir=dir,
    )
    assignment_list = [to_response(a) for a in assignments]
    subjects = crud.get_subjects(db)
    return templates.TemplateResponse(request, "index.html", {
        "assignments": assignment_list,
        "current_filter": status or "All",
        "subjects": subjects,
        "current_subject": subject or "",
        "search_query": search or "",
        "current_sort": sort or "due_date",
        "current_dir": dir or "asc",
    })


@app.get("/new", response_class=HTMLResponse)
def new_form(request: Request):
    return templates.TemplateResponse(request, "form.html", {
        "assignment": None,
        "edit": False,
    })


@app.get("/edit/{assignment_id}", response_class=HTMLResponse)
def edit_form(request: Request, assignment_id: int, db: Session = Depends(get_db)):
    assignment = crud.get_assignment(db, assignment_id)
    if not assignment:
        raise HTTPException(status_code=404, detail="Assignment not found")
    return templates.TemplateResponse(request, "form.html", {
        "assignment": to_response(assignment),
        "edit": True,
    })


# --- API Endpoints ---

@app.post("/assignments", response_model=AssignmentResponse, status_code=201, tags=["assignments"])
def create(data: AssignmentCreate, db: Session = Depends(get_db)):
    assignment = crud.create_assignment(db, data)
    return to_response(assignment)


@app.get("/assignments", response_model=list[AssignmentResponse], tags=["assignments"])
def list_all(
    status: str | None = Query(None),
    search: str | None = Query(None),
    subject: str | None = Query(None),
    sort: str | None = Query(None),
    dir: str | None = Query(None),
    db: Session = Depends(get_db),
):
    assignments = crud.get_assignments(
        db,
        status_filter=status,
        search=search,
        subject_filter=subject,
        sort_by=sort,
        sort_dir=dir,
    )
    return [to_response(a) for a in assignments]


@app.get("/assignments/{assignment_id}", response_model=AssignmentResponse, tags=["assignments"])
def get_one(assignment_id: int, db: Session = Depends(get_db)):
    assignment = crud.get_assignment(db, assignment_id)
    if not assignment:
        raise HTTPException(status_code=404, detail="Assignment not found")
    return to_response(assignment)


@app.put("/assignments/{assignment_id}", response_model=AssignmentResponse, tags=["assignments"])
def update(assignment_id: int, data: AssignmentUpdate, db: Session = Depends(get_db)):
    assignment = crud.update_assignment(db, assignment_id, data)
    if not assignment:
        raise HTTPException(status_code=404, detail="Assignment not found")
    return to_response(assignment)


@app.delete("/assignments/{assignment_id}", status_code=204, tags=["assignments"])
def delete(assignment_id: int, db: Session = Depends(get_db)):
    if not crud.delete_assignment(db, assignment_id):
        raise HTTPException(status_code=404, detail="Assignment not found")


@app.patch("/assignments/{assignment_id}/status", response_model=AssignmentResponse, tags=["assignments"])
def toggle(assignment_id: int, db: Session = Depends(get_db)):
    assignment = crud.toggle_status(db, assignment_id)
    if not assignment:
        raise HTTPException(status_code=404, detail="Assignment not found")
    return to_response(assignment)


@app.get("/health", tags=["system"])
def health():
    return {"status": "ok"}
