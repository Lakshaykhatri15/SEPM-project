"""Phase 6 tests: FastAPI endpoint integration tests."""


VALID_ASSIGNMENT = {
    "title": "Math Homework",
    "subject": "Mathematics",
    "description": "Chapter 5 exercises",
    "due_date": "2026-12-20",
}


# --- POST /assignments ---


class TestCreateEndpoint:
    def test_create_returns_201(self, client):
        res = client.post("/assignments", json=VALID_ASSIGNMENT)
        assert res.status_code == 201
        body = res.json()
        assert body["id"] is not None
        assert body["title"] == "Math Homework"
        assert body["subject"] == "Mathematics"
        assert body["description"] == "Chapter 5 exercises"
        assert body["due_date"] == "2026-12-20"
        assert body["status"] == "Pending"
        assert body["is_overdue"] is False

    def test_create_without_description(self, client):
        data = {"title": "Essay", "subject": "English", "due_date": "2026-12-18"}
        res = client.post("/assignments", json=data)
        assert res.status_code == 201
        assert res.json()["description"] is None

    def test_create_missing_title_returns_422(self, client):
        data = {"subject": "Math", "due_date": "2026-12-20"}
        res = client.post("/assignments", json=data)
        assert res.status_code == 422

    def test_create_empty_title_returns_422(self, client):
        data = {"title": "", "subject": "Math", "due_date": "2026-12-20"}
        res = client.post("/assignments", json=data)
        assert res.status_code == 422

    def test_create_whitespace_title_returns_422(self, client):
        data = {"title": "   ", "subject": "Math", "due_date": "2026-12-20"}
        res = client.post("/assignments", json=data)
        assert res.status_code == 422

    def test_create_missing_subject_returns_422(self, client):
        data = {"title": "HW", "due_date": "2026-12-20"}
        res = client.post("/assignments", json=data)
        assert res.status_code == 422

    def test_create_missing_due_date_returns_422(self, client):
        data = {"title": "HW", "subject": "Math"}
        res = client.post("/assignments", json=data)
        assert res.status_code == 422

    def test_create_invalid_date_returns_422(self, client):
        data = {"title": "HW", "subject": "Math", "due_date": "not-a-date"}
        res = client.post("/assignments", json=data)
        assert res.status_code == 422

    def test_create_empty_body_returns_422(self, client):
        res = client.post("/assignments", json={})
        assert res.status_code == 422

    def test_validation_error_has_field_and_message(self, client):
        data = {"title": "", "subject": "Math", "due_date": "2026-12-20"}
        res = client.post("/assignments", json=data)
        assert res.status_code == 422
        detail = res.json()["detail"]
        assert isinstance(detail, list)
        assert detail[0]["field"] == "title"
        assert "message" in detail[0]


# --- GET /assignments ---


class TestListEndpoint:
    def test_list_empty(self, client):
        res = client.get("/assignments")
        assert res.status_code == 200
        assert res.json() == []

    def test_list_returns_created_assignments(self, client):
        client.post("/assignments", json=VALID_ASSIGNMENT)
        client.post(
            "/assignments",
            json={"title": "Essay", "subject": "English", "due_date": "2026-12-18"},
        )
        res = client.get("/assignments")
        assert res.status_code == 200
        data = res.json()
        assert len(data) == 2

    def test_list_ordered_by_due_date(self, client):
        client.post(
            "/assignments",
            json={"title": "Later", "subject": "S", "due_date": "2026-12-25"},
        )
        client.post(
            "/assignments",
            json={"title": "Earlier", "subject": "S", "due_date": "2026-12-10"},
        )
        res = client.get("/assignments")
        data = res.json()
        assert data[0]["title"] == "Earlier"
        assert data[1]["title"] == "Later"

    def test_filter_by_pending(self, client):
        r1 = client.post("/assignments", json=VALID_ASSIGNMENT)
        aid = r1.json()["id"]
        client.patch(f"/assignments/{aid}/status")
        client.post(
            "/assignments",
            json={"title": "Pending One", "subject": "S", "due_date": "2026-12-18"},
        )
        res = client.get("/assignments?status=Pending")
        data = res.json()
        assert len(data) == 1
        assert data[0]["title"] == "Pending One"

    def test_filter_by_completed(self, client):
        r1 = client.post("/assignments", json=VALID_ASSIGNMENT)
        aid = r1.json()["id"]
        client.patch(f"/assignments/{aid}/status")
        res = client.get("/assignments?status=Completed")
        data = res.json()
        assert len(data) == 1
        assert data[0]["status"] == "Completed"

    def test_filter_invalid_status_returns_all(self, client):
        client.post("/assignments", json=VALID_ASSIGNMENT)
        res = client.get("/assignments?status=Bogus")
        assert len(res.json()) == 1


# --- GET /assignments/{id} ---


class TestGetOneEndpoint:
    def test_get_existing(self, client):
        r = client.post("/assignments", json=VALID_ASSIGNMENT)
        aid = r.json()["id"]
        res = client.get(f"/assignments/{aid}")
        assert res.status_code == 200
        assert res.json()["title"] == "Math Homework"

    def test_get_nonexistent_returns_404(self, client):
        res = client.get("/assignments/9999")
        assert res.status_code == 404
        assert res.json()["detail"] == "Assignment not found"


# --- PUT /assignments/{id} ---


class TestUpdateEndpoint:
    def test_update_title(self, client):
        r = client.post("/assignments", json=VALID_ASSIGNMENT)
        aid = r.json()["id"]
        res = client.put(f"/assignments/{aid}", json={"title": "Updated Title"})
        assert res.status_code == 200
        assert res.json()["title"] == "Updated Title"
        assert res.json()["subject"] == "Mathematics"

    def test_update_multiple_fields(self, client):
        r = client.post("/assignments", json=VALID_ASSIGNMENT)
        aid = r.json()["id"]
        res = client.put(
            f"/assignments/{aid}",
            json={"title": "New", "subject": "New Subj", "due_date": "2026-12-25"},
        )
        assert res.status_code == 200
        body = res.json()
        assert body["title"] == "New"
        assert body["subject"] == "New Subj"
        assert body["due_date"] == "2026-12-25"

    def test_update_status_via_put(self, client):
        r = client.post("/assignments", json=VALID_ASSIGNMENT)
        aid = r.json()["id"]
        res = client.put(f"/assignments/{aid}", json={"status": "Completed"})
        assert res.status_code == 200
        assert res.json()["status"] == "Completed"

    def test_update_invalid_status_returns_422(self, client):
        r = client.post("/assignments", json=VALID_ASSIGNMENT)
        aid = r.json()["id"]
        res = client.put(f"/assignments/{aid}", json={"status": "Done"})
        assert res.status_code == 422

    def test_update_nonexistent_returns_404(self, client):
        res = client.put("/assignments/9999", json={"title": "X"})
        assert res.status_code == 404

    def test_update_persists(self, client):
        r = client.post("/assignments", json=VALID_ASSIGNMENT)
        aid = r.json()["id"]
        client.put(f"/assignments/{aid}", json={"title": "Changed"})
        res = client.get(f"/assignments/{aid}")
        assert res.json()["title"] == "Changed"


# --- DELETE /assignments/{id} ---


class TestDeleteEndpoint:
    def test_delete_returns_204(self, client):
        r = client.post("/assignments", json=VALID_ASSIGNMENT)
        aid = r.json()["id"]
        res = client.delete(f"/assignments/{aid}")
        assert res.status_code == 204

    def test_delete_removes_from_list(self, client):
        r = client.post("/assignments", json=VALID_ASSIGNMENT)
        aid = r.json()["id"]
        client.delete(f"/assignments/{aid}")
        res = client.get("/assignments")
        assert len(res.json()) == 0

    def test_delete_nonexistent_returns_404(self, client):
        res = client.delete("/assignments/9999")
        assert res.status_code == 404

    def test_get_after_delete_returns_404(self, client):
        r = client.post("/assignments", json=VALID_ASSIGNMENT)
        aid = r.json()["id"]
        client.delete(f"/assignments/{aid}")
        res = client.get(f"/assignments/{aid}")
        assert res.status_code == 404


# --- PATCH /assignments/{id}/status ---


class TestToggleStatusEndpoint:
    def test_toggle_pending_to_completed(self, client):
        r = client.post("/assignments", json=VALID_ASSIGNMENT)
        aid = r.json()["id"]
        res = client.patch(f"/assignments/{aid}/status")
        assert res.status_code == 200
        assert res.json()["status"] == "Completed"

    def test_toggle_completed_to_pending(self, client):
        r = client.post("/assignments", json=VALID_ASSIGNMENT)
        aid = r.json()["id"]
        client.patch(f"/assignments/{aid}/status")
        res = client.patch(f"/assignments/{aid}/status")
        assert res.status_code == 200
        assert res.json()["status"] == "Pending"

    def test_toggle_nonexistent_returns_404(self, client):
        res = client.patch("/assignments/9999/status")
        assert res.status_code == 404

    def test_toggle_updates_is_overdue(self, client):
        from datetime import date, timedelta
        yesterday = (date.today() - timedelta(days=1)).isoformat()
        data = {
            "title": "Late",
            "subject": "Math",
            "due_date": yesterday,
        }
        r = client.post("/assignments", json=data)
        aid = r.json()["id"]
        assert r.json()["is_overdue"] is True
        res = client.patch(f"/assignments/{aid}/status")
        assert res.json()["is_overdue"] is False


# --- HTML page endpoints ---


class TestHTMLPages:
    def test_home_page_loads(self, client):
        res = client.get("/")
        assert res.status_code == 200
        assert "Assignments" in res.text

    def test_new_form_loads(self, client):
        res = client.get("/new")
        assert res.status_code == 200
        assert "New Assignment" in res.text

    def test_edit_form_loads(self, client):
        r = client.post("/assignments", json=VALID_ASSIGNMENT)
        aid = r.json()["id"]
        res = client.get(f"/edit/{aid}")
        assert res.status_code == 200
        assert "Edit Assignment" in res.text
        assert "Math Homework" in res.text

    def test_edit_nonexistent_returns_404(self, client):
        res = client.get("/edit/9999")
        assert res.status_code == 404

    def test_home_with_filter(self, client):
        res = client.get("/?status=Pending")
        assert res.status_code == 200

    def test_home_shows_assignment(self, client):
        client.post("/assignments", json=VALID_ASSIGNMENT)
        res = client.get("/")
        assert "Math Homework" in res.text
        assert "Mathematics" in res.text


# --- OpenAPI docs ---


class TestDocs:
    def test_openapi_schema_accessible(self, client):
        res = client.get("/openapi.json")
        assert res.status_code == 200
        schema = res.json()
        assert schema["info"]["title"] == "TaskTrack"
        assert "/assignments" in schema["paths"]

    def test_docs_page_loads(self, client):
        res = client.get("/docs")
        assert res.status_code == 200
