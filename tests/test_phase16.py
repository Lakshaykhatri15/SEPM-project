"""Phase 16 tests: search, sort, subject filter, combined filters,
/health, HTML vs JSON 404, and distant-past date validation."""

from datetime import date, timedelta

TOMORROW = (date.today() + timedelta(days=1)).isoformat()
YESTERDAY = (date.today() - timedelta(days=1)).isoformat()
DISTANT_PAST = (date.today() - timedelta(days=800)).isoformat()


def _create(client, title, subject, due_date=TOMORROW, description=None):
    payload = {"title": title, "subject": subject, "due_date": due_date}
    if description:
        payload["description"] = description
    r = client.post("/assignments", json=payload)
    assert r.status_code == 201
    return r.json()


# --- Health endpoint ---

class TestHealth:
    def test_health_returns_ok(self, client):
        r = client.get("/health")
        assert r.status_code == 200
        assert r.json() == {"status": "ok"}


# --- 404 behaviour ---

class TestNotFound:
    def test_api_404_returns_json(self, client):
        r = client.get("/assignments/9999")
        assert r.status_code == 404
        assert r.json()["detail"] == "Assignment not found"

    def test_html_404_returns_page(self, client):
        r = client.get("/edit/9999", headers={"accept": "text/html"})
        assert r.status_code == 404
        html = r.text
        assert "Page Not Found" in html or "not found" in html.lower()

    def test_nonexistent_route_html_404(self, client):
        r = client.get("/nonexistent", headers={"accept": "text/html"})
        assert r.status_code == 404
        assert "doesn't exist" in r.text or "Page Not Found" in r.text

    def test_nonexistent_route_json_404(self, client):
        r = client.get("/nonexistent")
        assert r.status_code == 404


# --- Search ---

class TestSearch:
    def test_search_by_title(self, client):
        _create(client, "Linear Algebra HW", "Math")
        _create(client, "Biology Lab", "Science")
        r = client.get("/assignments?search=algebra")
        data = r.json()
        assert len(data) == 1
        assert data[0]["title"] == "Linear Algebra HW"

    def test_search_by_subject(self, client):
        _create(client, "Task A", "Physics")
        _create(client, "Task B", "Chemistry")
        r = client.get("/assignments?search=physics")
        data = r.json()
        assert len(data) == 1
        assert data[0]["subject"] == "Physics"

    def test_search_case_insensitive(self, client):
        _create(client, "Calculus Exam", "Mathematics")
        r = client.get("/assignments?search=CALCULUS")
        assert len(r.json()) == 1

    def test_search_no_match(self, client):
        _create(client, "Some Task", "Some Subject")
        r = client.get("/assignments?search=nonexistent")
        assert len(r.json()) == 0

    def test_search_in_html(self, client):
        _create(client, "Searchable Assignment", "CS")
        r = client.get("/?search=Searchable")
        assert r.status_code == 200
        assert "Searchable Assignment" in r.text


# --- Subject filter ---

class TestSubjectFilter:
    def test_filter_by_subject(self, client):
        _create(client, "Task 1", "Math")
        _create(client, "Task 2", "English")
        _create(client, "Task 3", "Math")
        r = client.get("/assignments?subject=Math")
        data = r.json()
        assert len(data) == 2
        assert all(d["subject"] == "Math" for d in data)

    def test_filter_by_nonexistent_subject(self, client):
        _create(client, "Task 1", "Math")
        r = client.get("/assignments?subject=Art")
        assert len(r.json()) == 0

    def test_subject_dropdown_in_html(self, client):
        _create(client, "Task 1", "Physics")
        _create(client, "Task 2", "Chemistry")
        r = client.get("/")
        assert "Physics" in r.text
        assert "Chemistry" in r.text
        assert "subject-filter" in r.text


# --- Sorting ---

class TestSort:
    def test_sort_by_title_asc(self, client):
        _create(client, "Zebra", "S")
        _create(client, "Apple", "S")
        r = client.get("/assignments?sort=title&dir=asc")
        titles = [a["title"] for a in r.json()]
        assert titles == ["Apple", "Zebra"]

    def test_sort_by_title_desc(self, client):
        _create(client, "Zebra", "S")
        _create(client, "Apple", "S")
        r = client.get("/assignments?sort=title&dir=desc")
        titles = [a["title"] for a in r.json()]
        assert titles == ["Zebra", "Apple"]

    def test_sort_by_due_date(self, client):
        later = (date.today() + timedelta(days=10)).isoformat()
        _create(client, "Later", "S", due_date=later)
        _create(client, "Sooner", "S", due_date=TOMORROW)
        r = client.get("/assignments?sort=due_date&dir=asc")
        titles = [a["title"] for a in r.json()]
        assert titles == ["Sooner", "Later"]

    def test_sort_by_status(self, client):
        a1 = _create(client, "Done", "S")
        _create(client, "Todo", "S")
        client.patch(f"/assignments/{a1['id']}/status")
        r = client.get("/assignments?sort=status&dir=asc")
        statuses = [a["status"] for a in r.json()]
        assert statuses == ["Completed", "Pending"]

    def test_default_sort_is_due_date(self, client):
        later = (date.today() + timedelta(days=10)).isoformat()
        _create(client, "Later", "S", due_date=later)
        _create(client, "Sooner", "S", due_date=TOMORROW)
        r = client.get("/assignments")
        titles = [a["title"] for a in r.json()]
        assert titles == ["Sooner", "Later"]


# --- Combined filters ---

class TestCombinedFilters:
    def test_search_plus_status(self, client):
        a1 = _create(client, "Math HW 1", "Math")
        _create(client, "Math HW 2", "Math")
        client.patch(f"/assignments/{a1['id']}/status")
        r = client.get("/assignments?search=math&status=Pending")
        data = r.json()
        assert len(data) == 1
        assert data[0]["title"] == "Math HW 2"

    def test_subject_plus_sort(self, client):
        _create(client, "Z Task", "Math")
        _create(client, "A Task", "Math")
        _create(client, "M Task", "English")
        r = client.get("/assignments?subject=Math&sort=title&dir=asc")
        data = r.json()
        assert len(data) == 2
        assert data[0]["title"] == "A Task"
        assert data[1]["title"] == "Z Task"

    def test_all_filters_combined(self, client):
        later = (date.today() + timedelta(days=10)).isoformat()
        _create(client, "Math Final", "Math", due_date=later)
        _create(client, "Math Quiz", "Math", due_date=TOMORROW)
        _create(client, "English Essay", "English")
        r = client.get("/assignments?search=math&subject=Math&sort=due_date&dir=desc")
        data = r.json()
        assert len(data) == 2
        assert data[0]["title"] == "Math Final"

    def test_filters_persist_in_html(self, client):
        _create(client, "Task A", "Physics")
        r = client.get("/?status=Pending&search=Task&subject=Physics&sort=title&dir=asc")
        assert r.status_code == 200
        html = r.text
        assert "Task A" in html

    def test_invalid_sort_falls_back_to_due_date(self, client):
        _create(client, "Only One", "S")
        r = client.get("/assignments?sort=invalid_column")
        assert r.status_code == 200
        assert len(r.json()) == 1


# --- Distant past validation ---

class TestDistantPastValidation:
    def test_create_with_distant_past_rejected(self, client):
        r = client.post("/assignments", json={
            "title": "Old Task", "subject": "S", "due_date": DISTANT_PAST,
        })
        assert r.status_code == 422
        detail = r.json()["detail"]
        assert any("past" in e["message"].lower() for e in detail)

    def test_create_with_recent_past_accepted(self, client):
        r = client.post("/assignments", json={
            "title": "Recent Task", "subject": "S", "due_date": YESTERDAY,
        })
        assert r.status_code == 201

    def test_update_with_distant_past_rejected(self, client):
        a = _create(client, "Task", "S")
        r = client.put(f"/assignments/{a['id']}", json={"due_date": DISTANT_PAST})
        assert r.status_code == 422

    def test_update_with_recent_past_accepted(self, client):
        a = _create(client, "Task", "S")
        r = client.put(f"/assignments/{a['id']}", json={"due_date": YESTERDAY})
        assert r.status_code == 200

    def test_distant_past_does_not_create_record(self, client):
        client.post("/assignments", json={
            "title": "Ghost", "subject": "S", "due_date": DISTANT_PAST,
        })
        r = client.get("/assignments")
        assert len(r.json()) == 0
