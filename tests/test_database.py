"""Phase 5 tests: database layer, models, schemas, and CRUD operations."""

from datetime import date, timedelta

import pytest

from app.crud import (
    create_assignment,
    delete_assignment,
    get_assignment,
    get_assignments,
    is_overdue,
    toggle_status,
    update_assignment,
)
from app.schemas import AssignmentCreate, AssignmentUpdate

# --- Schema validation tests ---


class TestSchemas:
    def test_create_schema_valid(self):
        data = AssignmentCreate(
            title="Math HW", subject="Mathematics", due_date=date(2026, 12, 20)
        )
        assert data.title == "Math HW"
        assert data.subject == "Mathematics"
        assert data.description is None
        assert data.due_date == date(2026, 12, 20)

    def test_create_schema_strips_whitespace(self):
        data = AssignmentCreate(
            title="  Math HW  ", subject="  Maths  ", due_date=date(2026, 12, 20)
        )
        assert data.title == "Math HW"
        assert data.subject == "Maths"

    def test_create_schema_empty_description_becomes_none(self):
        data = AssignmentCreate(
            title="HW", subject="Maths", description="   ", due_date=date(2026, 12, 20)
        )
        assert data.description is None

    def test_create_schema_rejects_empty_title(self):
        with pytest.raises(ValueError):
            AssignmentCreate(title="", subject="Math", due_date=date(2026, 12, 20))

    def test_create_schema_rejects_whitespace_only_title(self):
        with pytest.raises(ValueError):
            AssignmentCreate(title="   ", subject="Math", due_date=date(2026, 12, 20))

    def test_create_schema_rejects_missing_due_date(self):
        with pytest.raises(ValueError):
            AssignmentCreate(title="HW", subject="Math", due_date=None)

    def test_create_schema_rejects_invalid_date(self):
        with pytest.raises(ValueError):
            AssignmentCreate(title="HW", subject="Math", due_date="not-a-date")

    def test_update_schema_valid_status(self):
        data = AssignmentUpdate(status="Completed")
        assert data.status == "Completed"

    def test_update_schema_rejects_invalid_status(self):
        with pytest.raises(ValueError):
            AssignmentUpdate(status="InProgress")

    def test_create_schema_rejects_title_over_200_chars(self):
        with pytest.raises(ValueError):
            AssignmentCreate(
                title="A" * 201, subject="Math", due_date=date(2026, 12, 20)
            )

    def test_create_schema_rejects_subject_over_100_chars(self):
        with pytest.raises(ValueError):
            AssignmentCreate(
                title="HW", subject="M" * 101, due_date=date(2026, 12, 20)
            )


# --- CRUD tests ---


class TestCRUD:
    def test_create_assignment(self, db_session):
        data = AssignmentCreate(
            title="Essay", subject="English", due_date=date(2026, 12, 15)
        )
        a = create_assignment(db_session, data)
        assert a.id is not None
        assert a.title == "Essay"
        assert a.subject == "English"
        assert a.due_date == date(2026, 12, 15)
        assert a.status == "Pending"
        assert a.created_at is not None

    def test_create_with_description(self, db_session):
        data = AssignmentCreate(
            title="Lab Report",
            subject="Chemistry",
            description="Write up experiment results",
            due_date=date(2026, 12, 18),
        )
        a = create_assignment(db_session, data)
        assert a.description == "Write up experiment results"

    def test_get_assignment_by_id(self, db_session):
        data = AssignmentCreate(
            title="Quiz Prep", subject="Physics", due_date=date(2026, 12, 20)
        )
        created = create_assignment(db_session, data)
        fetched = get_assignment(db_session, created.id)
        assert fetched is not None
        assert fetched.id == created.id
        assert fetched.title == "Quiz Prep"

    def test_get_assignment_not_found(self, db_session):
        result = get_assignment(db_session, 9999)
        assert result is None

    def test_get_all_assignments(self, db_session):
        create_assignment(
            db_session,
            AssignmentCreate(title="A1", subject="S1", due_date=date(2026, 12, 15)),
        )
        create_assignment(
            db_session,
            AssignmentCreate(title="A2", subject="S2", due_date=date(2026, 12, 10)),
        )
        assignments = get_assignments(db_session)
        assert len(assignments) == 2
        assert assignments[0].due_date <= assignments[1].due_date

    def test_filter_by_pending(self, db_session):
        create_assignment(
            db_session,
            AssignmentCreate(title="A1", subject="S1", due_date=date(2026, 12, 15)),
        )
        a2 = create_assignment(
            db_session,
            AssignmentCreate(title="A2", subject="S2", due_date=date(2026, 12, 16)),
        )
        toggle_status(db_session, a2.id)
        pending = get_assignments(db_session, status_filter="Pending")
        completed = get_assignments(db_session, status_filter="Completed")
        assert len(pending) == 1
        assert pending[0].title == "A1"
        assert len(completed) == 1
        assert completed[0].title == "A2"

    def test_filter_ignores_invalid_status(self, db_session):
        create_assignment(
            db_session,
            AssignmentCreate(title="A1", subject="S1", due_date=date(2026, 12, 15)),
        )
        result = get_assignments(db_session, status_filter="InvalidStatus")
        assert len(result) == 1

    def test_update_assignment(self, db_session):
        data = AssignmentCreate(
            title="Old Title", subject="Math", due_date=date(2026, 12, 15)
        )
        a = create_assignment(db_session, data)
        updated = update_assignment(
            db_session, a.id, AssignmentUpdate(title="New Title")
        )
        assert updated is not None
        assert updated.title == "New Title"
        assert updated.subject == "Math"

    def test_update_nonexistent_returns_none(self, db_session):
        result = update_assignment(
            db_session, 9999, AssignmentUpdate(title="X")
        )
        assert result is None

    def test_delete_assignment(self, db_session):
        data = AssignmentCreate(
            title="To Delete", subject="Math", due_date=date(2026, 12, 15)
        )
        a = create_assignment(db_session, data)
        assert delete_assignment(db_session, a.id) is True
        assert get_assignment(db_session, a.id) is None

    def test_delete_nonexistent_returns_false(self, db_session):
        assert delete_assignment(db_session, 9999) is False

    def test_toggle_status_pending_to_completed(self, db_session):
        data = AssignmentCreate(
            title="Toggle Me", subject="Science", due_date=date(2026, 12, 15)
        )
        a = create_assignment(db_session, data)
        assert a.status == "Pending"
        toggled = toggle_status(db_session, a.id)
        assert toggled.status == "Completed"

    def test_toggle_status_completed_to_pending(self, db_session):
        data = AssignmentCreate(
            title="Toggle Back", subject="Science", due_date=date(2026, 12, 15)
        )
        a = create_assignment(db_session, data)
        toggle_status(db_session, a.id)
        toggled = toggle_status(db_session, a.id)
        assert toggled.status == "Pending"

    def test_toggle_nonexistent_returns_none(self, db_session):
        result = toggle_status(db_session, 9999)
        assert result is None


# --- Overdue logic tests ---


class TestOverdueLogic:
    def test_past_due_pending_is_overdue(self, db_session):
        data = AssignmentCreate(
            title="Late",
            subject="Math",
            due_date=date.today() - timedelta(days=1),
        )
        a = create_assignment(db_session, data)
        assert is_overdue(a) is True

    def test_due_today_pending_is_not_overdue(self, db_session):
        data = AssignmentCreate(
            title="Today", subject="Math", due_date=date.today()
        )
        a = create_assignment(db_session, data)
        assert is_overdue(a) is False

    def test_future_due_pending_is_not_overdue(self, db_session):
        data = AssignmentCreate(
            title="Future",
            subject="Math",
            due_date=date.today() + timedelta(days=5),
        )
        a = create_assignment(db_session, data)
        assert is_overdue(a) is False

    def test_past_due_completed_is_not_overdue(self, db_session):
        data = AssignmentCreate(
            title="Done Late",
            subject="Math",
            due_date=date.today() - timedelta(days=3),
        )
        a = create_assignment(db_session, data)
        toggle_status(db_session, a.id)
        assert a.status == "Completed"
        assert is_overdue(a) is False


# --- Persistence test ---


class TestPersistence:
    def test_data_survives_session_close(self, db_session):
        data = AssignmentCreate(
            title="Persist Me", subject="History", due_date=date(2026, 12, 20)
        )
        a = create_assignment(db_session, data)
        saved_id = a.id
        db_session.close()

        from sqlalchemy import create_engine
        from sqlalchemy.orm import sessionmaker

        engine2 = create_engine(
            "sqlite:///./test_tasktrack.db",
            connect_args={"check_same_thread": False},
        )
        Session2 = sessionmaker(bind=engine2)
        s2 = Session2()
        fetched = get_assignment(s2, saved_id)
        assert fetched is not None
        assert fetched.title == "Persist Me"
        s2.close()
        engine2.dispose()
