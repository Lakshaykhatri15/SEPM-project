"""Phase 7 tests: input validation and error handling."""

import pytest
from app.schemas import AssignmentCreate, AssignmentUpdate


# --- Server-side validation via API ---


class TestCreateValidation:
    """POST /assignments — every required field rejected when missing or invalid."""

    def test_missing_title(self, client):
        res = client.post("/assignments", json={"subject": "Math", "due_date": "2026-12-20"})
        assert res.status_code == 422
        detail = res.json()["detail"]
        fields = [e["field"] for e in detail]
        assert "title" in fields

    def test_empty_string_title(self, client):
        res = client.post("/assignments", json={"title": "", "subject": "Math", "due_date": "2026-12-20"})
        assert res.status_code == 422
        msgs = [e["message"] for e in res.json()["detail"]]
        assert any("empty" in m.lower() or "character" in m.lower() for m in msgs)

    def test_whitespace_only_title(self, client):
        res = client.post("/assignments", json={"title": "   ", "subject": "Math", "due_date": "2026-12-20"})
        assert res.status_code == 422

    def test_title_over_max_length(self, client):
        res = client.post("/assignments", json={"title": "A" * 201, "subject": "Math", "due_date": "2026-12-20"})
        assert res.status_code == 422
        msgs = [e["message"] for e in res.json()["detail"]]
        assert any("200" in m for m in msgs)

    def test_missing_subject(self, client):
        res = client.post("/assignments", json={"title": "HW", "due_date": "2026-12-20"})
        assert res.status_code == 422
        fields = [e["field"] for e in res.json()["detail"]]
        assert "subject" in fields

    def test_empty_string_subject(self, client):
        res = client.post("/assignments", json={"title": "HW", "subject": "", "due_date": "2026-12-20"})
        assert res.status_code == 422

    def test_subject_over_max_length(self, client):
        res = client.post("/assignments", json={"title": "HW", "subject": "S" * 101, "due_date": "2026-12-20"})
        assert res.status_code == 422

    def test_missing_due_date(self, client):
        res = client.post("/assignments", json={"title": "HW", "subject": "Math"})
        assert res.status_code == 422
        fields = [e["field"] for e in res.json()["detail"]]
        assert "due_date" in fields

    def test_invalid_date_string(self, client):
        res = client.post("/assignments", json={"title": "HW", "subject": "Math", "due_date": "not-a-date"})
        assert res.status_code == 422
        msgs = [e["message"] for e in res.json()["detail"]]
        assert any("date" in m.lower() or "YYYY-MM-DD" in m for m in msgs)

    def test_invalid_date_format(self, client):
        res = client.post("/assignments", json={"title": "HW", "subject": "Math", "due_date": "12/20/2026"})
        assert res.status_code == 422

    def test_null_due_date(self, client):
        res = client.post("/assignments", json={"title": "HW", "subject": "Math", "due_date": None})
        assert res.status_code == 422

    def test_empty_body(self, client):
        res = client.post("/assignments", json={})
        assert res.status_code == 422
        fields = [e["field"] for e in res.json()["detail"]]
        assert "title" in fields
        assert "subject" in fields
        assert "due_date" in fields

    def test_multiple_errors_returned(self, client):
        res = client.post("/assignments", json={})
        assert res.status_code == 422
        assert len(res.json()["detail"]) >= 3


class TestUpdateValidation:
    """PUT /assignments/{id} — rejects invalid status and field values."""

    def _create(self, client):
        r = client.post("/assignments", json={
            "title": "HW", "subject": "Math", "due_date": "2026-12-20"
        })
        return r.json()["id"]

    def test_invalid_status_rejected(self, client):
        aid = self._create(client)
        res = client.put(f"/assignments/{aid}", json={"status": "Done"})
        assert res.status_code == 422
        msgs = [e["message"] for e in res.json()["detail"]]
        assert any("Pending" in m or "Completed" in m for m in msgs)

    def test_invalid_status_in_progress(self, client):
        aid = self._create(client)
        res = client.put(f"/assignments/{aid}", json={"status": "In Progress"})
        assert res.status_code == 422

    def test_empty_title_on_update_rejected(self, client):
        aid = self._create(client)
        res = client.put(f"/assignments/{aid}", json={"title": ""})
        assert res.status_code == 422

    def test_invalid_date_on_update_rejected(self, client):
        aid = self._create(client)
        res = client.put(f"/assignments/{aid}", json={"due_date": "bad"})
        assert res.status_code == 422

    def test_valid_partial_update_accepted(self, client):
        aid = self._create(client)
        res = client.put(f"/assignments/{aid}", json={"title": "Updated"})
        assert res.status_code == 200
        assert res.json()["title"] == "Updated"


class TestErrorResponseFormat:
    """Validation errors return a consistent, human-readable format."""

    def test_error_has_field_and_message_keys(self, client):
        res = client.post("/assignments", json={"title": "", "subject": "Math", "due_date": "2026-12-20"})
        assert res.status_code == 422
        for item in res.json()["detail"]:
            assert "field" in item
            assert "message" in item
            assert isinstance(item["field"], str)
            assert isinstance(item["message"], str)

    def test_friendly_title_message(self, client):
        res = client.post("/assignments", json={"subject": "Math", "due_date": "2026-12-20"})
        msgs = [e["message"] for e in res.json()["detail"] if e["field"] == "title"]
        assert len(msgs) == 1
        assert msgs[0] == "Title is required."

    def test_friendly_subject_message(self, client):
        res = client.post("/assignments", json={"title": "HW", "due_date": "2026-12-20"})
        msgs = [e["message"] for e in res.json()["detail"] if e["field"] == "subject"]
        assert len(msgs) == 1
        assert msgs[0] == "Subject is required."

    def test_friendly_due_date_message(self, client):
        res = client.post("/assignments", json={"title": "HW", "subject": "Math"})
        msgs = [e["message"] for e in res.json()["detail"] if e["field"] == "due_date"]
        assert len(msgs) == 1
        assert msgs[0] == "Due date is required."

    def test_friendly_invalid_date_message(self, client):
        res = client.post("/assignments", json={"title": "HW", "subject": "Math", "due_date": "nope"})
        msgs = [e["message"] for e in res.json()["detail"] if e["field"] == "due_date"]
        assert len(msgs) == 1
        assert "YYYY-MM-DD" in msgs[0]

    def test_friendly_status_message(self, client):
        aid = client.post("/assignments", json={
            "title": "HW", "subject": "Math", "due_date": "2026-12-20"
        }).json()["id"]
        res = client.put(f"/assignments/{aid}", json={"status": "Bogus"})
        msgs = [e["message"] for e in res.json()["detail"] if e["field"] == "status"]
        assert len(msgs) == 1
        assert "Pending" in msgs[0] and "Completed" in msgs[0]


class TestNoInvalidRecordsCreated:
    """Validation errors must never create or modify records."""

    def test_failed_create_leaves_db_empty(self, client):
        client.post("/assignments", json={"title": "", "subject": "", "due_date": ""})
        res = client.get("/assignments")
        assert res.json() == []

    def test_failed_update_leaves_record_unchanged(self, client):
        r = client.post("/assignments", json={
            "title": "Original", "subject": "Math", "due_date": "2026-12-20"
        })
        aid = r.json()["id"]
        client.put(f"/assignments/{aid}", json={"status": "Invalid"})
        res = client.get(f"/assignments/{aid}")
        assert res.json()["title"] == "Original"
        assert res.json()["status"] == "Pending"

    def test_multiple_bad_creates_leave_db_empty(self, client):
        client.post("/assignments", json={})
        client.post("/assignments", json={"title": "X"})
        client.post("/assignments", json={"title": "X", "subject": "Y", "due_date": "bad"})
        res = client.get("/assignments")
        assert res.json() == []


class TestHTTPErrorCodes:
    """Correct HTTP status codes for all error scenarios."""

    def test_404_on_get_missing(self, client):
        res = client.get("/assignments/9999")
        assert res.status_code == 404
        assert res.json()["detail"] == "Assignment not found"

    def test_404_on_update_missing(self, client):
        res = client.put("/assignments/9999", json={"title": "X"})
        assert res.status_code == 404

    def test_404_on_delete_missing(self, client):
        res = client.delete("/assignments/9999")
        assert res.status_code == 404

    def test_404_on_toggle_missing(self, client):
        res = client.patch("/assignments/9999/status")
        assert res.status_code == 404

    def test_404_on_edit_page_missing(self, client):
        res = client.get("/edit/9999")
        assert res.status_code == 404
