from datetime import date

from sqlalchemy.orm import Session

from app.models import Assignment
from app.schemas import AssignmentCreate, AssignmentUpdate


def create_assignment(db: Session, data: AssignmentCreate) -> Assignment:
    assignment = Assignment(
        title=data.title,
        subject=data.subject,
        description=data.description,
        due_date=data.due_date,
        status="Pending",
    )
    db.add(assignment)
    db.commit()
    db.refresh(assignment)
    return assignment


def get_assignments(
    db: Session,
    status_filter: str | None = None,
    search: str | None = None,
    subject_filter: str | None = None,
    sort_by: str | None = None,
    sort_dir: str | None = None,
) -> list[Assignment]:
    query = db.query(Assignment)
    if status_filter in ("Pending", "Completed"):
        query = query.filter(Assignment.status == status_filter)
    if subject_filter:
        query = query.filter(Assignment.subject == subject_filter)
    if search:
        term = f"%{search}%"
        query = query.filter(
            (Assignment.title.ilike(term)) | (Assignment.subject.ilike(term))
        )
    sort_column = {
        "title": Assignment.title,
        "subject": Assignment.subject,
        "due_date": Assignment.due_date,
        "status": Assignment.status,
    }.get(sort_by or "", Assignment.due_date)
    if sort_dir == "desc":
        query = query.order_by(sort_column.desc())
    else:
        query = query.order_by(sort_column)
    return query.all()


def get_subjects(db: Session) -> list[str]:
    rows = db.query(Assignment.subject).distinct().order_by(Assignment.subject).all()
    return [r[0] for r in rows]


def get_assignment(db: Session, assignment_id: int) -> Assignment | None:
    return db.query(Assignment).filter(Assignment.id == assignment_id).first()


def update_assignment(db: Session, assignment_id: int, data: AssignmentUpdate) -> Assignment | None:
    assignment = get_assignment(db, assignment_id)
    if not assignment:
        return None
    update_data = data.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(assignment, key, value)
    db.commit()
    db.refresh(assignment)
    return assignment


def delete_assignment(db: Session, assignment_id: int) -> bool:
    assignment = get_assignment(db, assignment_id)
    if not assignment:
        return False
    db.delete(assignment)
    db.commit()
    return True


def toggle_status(db: Session, assignment_id: int) -> Assignment | None:
    assignment = get_assignment(db, assignment_id)
    if not assignment:
        return None
    assignment.status = "Completed" if assignment.status == "Pending" else "Pending"
    db.commit()
    db.refresh(assignment)
    return assignment


def is_overdue(assignment: Assignment) -> bool:
    return assignment.due_date < date.today() and assignment.status != "Completed"
