"""Phase 9 tests: overdue logic, status management, and their interaction."""

from datetime import date, timedelta

import pytest

from app.crud import create_assignment, is_overdue, toggle_status
from app.schemas import AssignmentCreate


YESTERDAY = (date.today() - timedelta(days=1)).isoformat()
TODAY = date.today().isoformat()
TOMORROW = (date.today() + timedelta(days=1)).isoformat()
LAST_WEEK = (date.today() - timedelta(days=7)).isoformat()
NEXT_WEEK = (date.today() + timedelta(days=7)).isoformat()


def _make(client, title="HW", subject="Math", due_date=TOMORROW):
    r = client.post("/assignments", json={
        "title": title, "subject": subject, "due_date": due_date,
    })
    return r.json()


# --- Core overdue logic (unit level) ---


class TestOverdueRule:
    """is_overdue = due_date < today AND status != Completed"""

    def test_yesterday_pending_is_overdue(self, db_session):
        a = create_assignment(db_session, AssignmentCreate(
            title="A", subject="S", due_date=date.today() - timedelta(days=1),
        ))
        assert is_overdue(a) is True

    def test_last_week_pending_is_overdue(self, db_session):
        a = create_assignment(db_session, AssignmentCreate(
            title="A", subject="S", due_date=date.today() - timedelta(days=7),
        ))
        assert is_overdue(a) is True

    def test_today_pending_is_not_overdue(self, db_session):
        a = create_assignment(db_session, AssignmentCreate(
            title="A", subject="S", due_date=date.today(),
        ))
        assert is_overdue(a) is False

    def test_tomorrow_pending_is_not_overdue(self, db_session):
        a = create_assignment(db_session, AssignmentCreate(
            title="A", subject="S", due_date=date.today() + timedelta(days=1),
        ))
        assert is_overdue(a) is False

    def test_next_week_pending_is_not_overdue(self, db_session):
        a = create_assignment(db_session, AssignmentCreate(
            title="A", subject="S", due_date=date.today() + timedelta(days=7),
        ))
        assert is_overdue(a) is False

    def test_yesterday_completed_is_not_overdue(self, db_session):
        a = create_assignment(db_session, AssignmentCreate(
            title="A", subject="S", due_date=date.today() - timedelta(days=1),
        ))
        toggle_status(db_session, a.id)
        assert a.status == "Completed"
        assert is_overdue(a) is False

    def test_last_week_completed_is_not_overdue(self, db_session):
        a = create_assignment(db_session, AssignmentCreate(
            title="A", subject="S", due_date=date.today() - timedelta(days=7),
        ))
        toggle_status(db_session, a.id)
        assert is_overdue(a) is False

    def test_today_completed_is_not_overdue(self, db_session):
        a = create_assignment(db_session, AssignmentCreate(
            title="A", subject="S", due_date=date.today(),
        ))
        toggle_status(db_session, a.id)
        assert is_overdue(a) is False

    def test_tomorrow_completed_is_not_overdue(self, db_session):
        a = create_assignment(db_session, AssignmentCreate(
            title="A", subject="S", due_date=date.today() + timedelta(days=1),
        ))
        toggle_status(db_session, a.id)
        assert is_overdue(a) is False


# --- Overdue in API responses ---


class TestOverdueInAPI:
    """The is_overdue field is computed correctly in every API endpoint."""

    def test_create_past_due_shows_overdue(self, client):
        data = _make(client, due_date=YESTERDAY)
        assert data["is_overdue"] is True

    def test_create_future_due_not_overdue(self, client):
        data = _make(client, due_date=TOMORROW)
        assert data["is_overdue"] is False

    def test_create_today_not_overdue(self, client):
        data = _make(client, due_date=TODAY)
        assert data["is_overdue"] is False

    def test_list_includes_overdue_flag(self, client):
        _make(client, title="Late", due_date=YESTERDAY)
        _make(client, title="OK", due_date=TOMORROW)
        res = client.get("/assignments")
        items = {a["title"]: a["is_overdue"] for a in res.json()}
        assert items["Late"] is True
        assert items["OK"] is False

    def test_get_one_includes_overdue(self, client):
        d = _make(client, due_date=YESTERDAY)
        res = client.get(f"/assignments/{d['id']}")
        assert res.json()["is_overdue"] is True

    def test_update_does_not_affect_overdue_computation(self, client):
        d = _make(client, due_date=YESTERDAY)
        res = client.put(f"/assignments/{d['id']}", json={"title": "Renamed"})
        assert res.json()["is_overdue"] is True


# --- Status toggle interactions ---


class TestStatusToggle:
    """Toggling status is the only state transition; overdue is NOT a status."""

    def test_new_assignment_defaults_to_pending(self, client):
        d = _make(client)
        assert d["status"] == "Pending"

    def test_toggle_to_completed(self, client):
        d = _make(client)
        res = client.patch(f"/assignments/{d['id']}/status")
        assert res.json()["status"] == "Completed"

    def test_toggle_back_to_pending(self, client):
        d = _make(client)
        client.patch(f"/assignments/{d['id']}/status")
        res = client.patch(f"/assignments/{d['id']}/status")
        assert res.json()["status"] == "Pending"

    def test_completing_overdue_clears_overdue(self, client):
        d = _make(client, due_date=YESTERDAY)
        assert d["is_overdue"] is True
        res = client.patch(f"/assignments/{d['id']}/status")
        assert res.json()["status"] == "Completed"
        assert res.json()["is_overdue"] is False

    def test_reopening_past_due_restores_overdue(self, client):
        d = _make(client, due_date=YESTERDAY)
        client.patch(f"/assignments/{d['id']}/status")  # Completed
        res = client.patch(f"/assignments/{d['id']}/status")  # back to Pending
        assert res.json()["status"] == "Pending"
        assert res.json()["is_overdue"] is True

    def test_completing_future_due_no_overdue(self, client):
        d = _make(client, due_date=NEXT_WEEK)
        res = client.patch(f"/assignments/{d['id']}/status")
        assert res.json()["status"] == "Completed"
        assert res.json()["is_overdue"] is False

    def test_status_via_put_also_works(self, client):
        d = _make(client, due_date=YESTERDAY)
        res = client.put(f"/assignments/{d['id']}", json={"status": "Completed"})
        assert res.json()["status"] == "Completed"
        assert res.json()["is_overdue"] is False


# --- Overdue visual indicators in HTML ---


class TestOverdueInHTML:
    """The home page shows correct visual indicators for overdue assignments."""

    def test_overdue_row_has_class(self, client):
        _make(client, title="Late HW", due_date=YESTERDAY)
        res = client.get("/")
        assert 'class="overdue' in res.text or "class='overdue" in res.text

    def test_overdue_badge_shown(self, client):
        _make(client, title="Late HW", due_date=YESTERDAY)
        res = client.get("/")
        assert "OVERDUE" in res.text
        assert "badge-overdue" in res.text

    def test_no_overdue_badge_for_future(self, client):
        _make(client, title="Future HW", due_date=NEXT_WEEK)
        html = client.get("/").text
        assert "OVERDUE" not in html

    def test_no_overdue_badge_for_completed_past_due(self, client):
        d = _make(client, due_date=YESTERDAY)
        client.patch(f"/assignments/{d['id']}/status")
        html = client.get("/").text
        assert "OVERDUE" not in html

    def test_no_overdue_badge_for_due_today(self, client):
        _make(client, title="Today HW", due_date=TODAY)
        html = client.get("/").text
        assert "OVERDUE" not in html

    def test_completed_row_has_class(self, client):
        d = _make(client, due_date=TOMORROW)
        client.patch(f"/assignments/{d['id']}/status")
        html = client.get("/").text
        assert "completed" in html


# --- Filter + overdue interaction ---


class TestFilterWithOverdue:
    """Filtering by status returns correct overdue flags."""

    def test_filter_pending_includes_overdue(self, client):
        _make(client, title="Late", due_date=LAST_WEEK)
        _make(client, title="OK", due_date=NEXT_WEEK)
        d3 = _make(client, title="Done Late", due_date=LAST_WEEK)
        client.patch(f"/assignments/{d3['id']}/status")

        res = client.get("/assignments?status=Pending")
        items = res.json()
        titles = [a["title"] for a in items]
        assert "Late" in titles
        assert "OK" in titles
        assert "Done Late" not in titles
        overdue_item = next(a for a in items if a["title"] == "Late")
        assert overdue_item["is_overdue"] is True

    def test_filter_completed_excludes_overdue(self, client):
        d = _make(client, due_date=LAST_WEEK)
        client.patch(f"/assignments/{d['id']}/status")
        res = client.get("/assignments?status=Completed")
        items = res.json()
        assert len(items) == 1
        assert items[0]["is_overdue"] is False

    def test_filter_all_shows_mixed(self, client):
        _make(client, title="Late", due_date=YESTERDAY)
        d2 = _make(client, title="Done", due_date=TOMORROW)
        client.patch(f"/assignments/{d2['id']}/status")
        res = client.get("/assignments")
        items = {a["title"]: a for a in res.json()}
        assert items["Late"]["is_overdue"] is True
        assert items["Done"]["is_overdue"] is False
