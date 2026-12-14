"""Phase 10 tests: end-to-end workflow and edge cases."""

from datetime import date, timedelta

YESTERDAY = (date.today() - timedelta(days=1)).isoformat()
TOMORROW = (date.today() + timedelta(days=1)).isoformat()


class TestFullWorkflow:
    """Simulate the complete user journey: create → list → edit → complete → filter → delete."""

    def test_complete_lifecycle(self, client):
        # 1. Start with empty list
        res = client.get("/assignments")
        assert res.json() == []

        # 2. Create first assignment
        r1 = client.post("/assignments", json={
            "title": "Math Homework",
            "subject": "Mathematics",
            "description": "Chapter 5 problems",
            "due_date": TOMORROW,
        })
        assert r1.status_code == 201
        a1 = r1.json()
        assert a1["status"] == "Pending"
        assert a1["is_overdue"] is False

        # 3. Create second assignment (overdue)
        r2 = client.post("/assignments", json={
            "title": "History Essay",
            "subject": "History",
            "due_date": YESTERDAY,
        })
        assert r2.status_code == 201
        a2 = r2.json()
        assert a2["is_overdue"] is True

        # 4. List shows both
        res = client.get("/assignments")
        assert len(res.json()) == 2

        # 5. Edit first assignment
        res = client.put(f"/assignments/{a1['id']}", json={
            "title": "Math Homework (Updated)",
            "description": "Chapter 5 & 6 problems",
        })
        assert res.status_code == 200
        assert res.json()["title"] == "Math Homework (Updated)"
        assert res.json()["description"] == "Chapter 5 & 6 problems"
        assert res.json()["subject"] == "Mathematics"

        # 6. Complete the overdue assignment
        res = client.patch(f"/assignments/{a2['id']}/status")
        assert res.json()["status"] == "Completed"
        assert res.json()["is_overdue"] is False

        # 7. Filter by Pending — only updated math homework
        res = client.get("/assignments?status=Pending")
        items = res.json()
        assert len(items) == 1
        assert items[0]["title"] == "Math Homework (Updated)"

        # 8. Filter by Completed — only history essay
        res = client.get("/assignments?status=Completed")
        items = res.json()
        assert len(items) == 1
        assert items[0]["title"] == "History Essay"

        # 9. Delete the completed assignment
        res = client.delete(f"/assignments/{a2['id']}")
        assert res.status_code == 204

        # 10. Verify only one remains
        res = client.get("/assignments")
        items = res.json()
        assert len(items) == 1
        assert items[0]["title"] == "Math Homework (Updated)"

        # 11. Deleted assignment is truly gone
        res = client.get(f"/assignments/{a2['id']}")
        assert res.status_code == 404

    def test_create_edit_complete_reopen(self, client):
        r = client.post("/assignments", json={
            "title": "Lab Report", "subject": "Chemistry", "due_date": YESTERDAY,
        })
        aid = r.json()["id"]
        assert r.json()["is_overdue"] is True

        # Complete it
        res = client.patch(f"/assignments/{aid}/status")
        assert res.json()["status"] == "Completed"
        assert res.json()["is_overdue"] is False

        # Reopen it — overdue returns
        res = client.patch(f"/assignments/{aid}/status")
        assert res.json()["status"] == "Pending"
        assert res.json()["is_overdue"] is True

        # Edit the due date to the future — overdue clears
        res = client.put(f"/assignments/{aid}", json={"due_date": TOMORROW})
        assert res.json()["is_overdue"] is False
        assert res.json()["status"] == "Pending"


class TestHTMLWorkflow:
    """Verify the HTML pages reflect the correct state at each step."""

    def test_home_empty_state(self, client):
        html = client.get("/").text
        assert "No assignments yet" in html
        assert "Create your first assignment" in html

    def test_home_shows_data_after_create(self, client):
        client.post("/assignments", json={
            "title": "Physics Lab", "subject": "Physics", "due_date": TOMORROW,
        })
        html = client.get("/").text
        assert "Physics Lab" in html
        assert "Physics" in html
        assert "1 assignment" in html

    def test_home_count_updates(self, client):
        client.post("/assignments", json={
            "title": "A1", "subject": "S1", "due_date": TOMORROW,
        })
        client.post("/assignments", json={
            "title": "A2", "subject": "S2", "due_date": TOMORROW,
        })
        html = client.get("/").text
        assert "2 assignments" in html

    def test_home_filter_shows_count_label(self, client):
        client.post("/assignments", json={
            "title": "A1", "subject": "S1", "due_date": TOMORROW,
        })
        html = client.get("/?status=Pending").text
        assert "Pending" in html

    def test_edit_form_prefilled(self, client):
        r = client.post("/assignments", json={
            "title": "Prefill Test",
            "subject": "Testing",
            "description": "Some desc",
            "due_date": "2026-12-25",
        })
        aid = r.json()["id"]
        html = client.get(f"/edit/{aid}").text
        assert "Prefill Test" in html
        assert "Testing" in html
        assert "Some desc" in html
        assert "2026-12-25" in html

    def test_home_after_delete_shows_empty(self, client):
        r = client.post("/assignments", json={
            "title": "To Delete", "subject": "S", "due_date": TOMORROW,
        })
        aid = r.json()["id"]
        client.delete(f"/assignments/{aid}")
        html = client.get("/").text
        assert "No assignments yet" in html


class TestEdgeCases:
    """Edge cases and boundary conditions."""

    def test_create_many_assignments(self, client):
        for i in range(20):
            client.post("/assignments", json={
                "title": f"Assignment {i}",
                "subject": f"Subject {i}",
                "due_date": TOMORROW,
            })
        res = client.get("/assignments")
        assert len(res.json()) == 20

    def test_title_at_max_length(self, client):
        title = "A" * 200
        r = client.post("/assignments", json={
            "title": title, "subject": "S", "due_date": TOMORROW,
        })
        assert r.status_code == 201
        assert r.json()["title"] == title

    def test_subject_at_max_length(self, client):
        subject = "S" * 100
        r = client.post("/assignments", json={
            "title": "T", "subject": subject, "due_date": TOMORROW,
        })
        assert r.status_code == 201
        assert r.json()["subject"] == subject

    def test_description_with_special_characters(self, client):
        desc = 'Test <script>alert("xss")</script> & "quotes" & \'apostrophes\''
        r = client.post("/assignments", json={
            "title": "Special", "subject": "S", "description": desc, "due_date": TOMORROW,
        })
        assert r.status_code == 201
        assert r.json()["description"] == desc

    def test_special_chars_escaped_in_html(self, client):
        client.post("/assignments", json={
            "title": '<script>alert("xss")</script>',
            "subject": "S",
            "due_date": TOMORROW,
        })
        html = client.get("/").text
        assert '<script>alert("xss")</script>' not in html
        assert "&lt;script&gt;" in html

    def test_delete_then_create_only_new_remains(self, client):
        r1 = client.post("/assignments", json={
            "title": "First", "subject": "S", "due_date": TOMORROW,
        })
        id1 = r1.json()["id"]
        client.delete(f"/assignments/{id1}")
        client.post("/assignments", json={
            "title": "Second", "subject": "S", "due_date": TOMORROW,
        })
        res = client.get("/assignments")
        assert len(res.json()) == 1
        assert res.json()[0]["title"] == "Second"

    def test_update_all_fields_at_once(self, client):
        r = client.post("/assignments", json={
            "title": "Old", "subject": "Old S", "description": "Old D", "due_date": TOMORROW,
        })
        aid = r.json()["id"]
        res = client.put(f"/assignments/{aid}", json={
            "title": "New",
            "subject": "New S",
            "description": "New D",
            "due_date": "2026-12-31",
            "status": "Completed",
        })
        assert res.status_code == 200
        body = res.json()
        assert body["title"] == "New"
        assert body["subject"] == "New S"
        assert body["description"] == "New D"
        assert body["due_date"] == "2026-12-31"
        assert body["status"] == "Completed"

    def test_update_description_to_empty_becomes_none(self, client):
        r = client.post("/assignments", json={
            "title": "T", "subject": "S", "description": "Has desc", "due_date": TOMORROW,
        })
        aid = r.json()["id"]
        res = client.put(f"/assignments/{aid}", json={"description": ""})
        assert res.json()["description"] is None

    def test_concurrent_toggle_idempotent(self, client):
        r = client.post("/assignments", json={
            "title": "T", "subject": "S", "due_date": TOMORROW,
        })
        aid = r.json()["id"]
        # Toggle 4 times: Pending → Completed → Pending → Completed
        for expected in ["Completed", "Pending", "Completed", "Pending"]:
            res = client.patch(f"/assignments/{aid}/status")
            assert res.json()["status"] == expected
