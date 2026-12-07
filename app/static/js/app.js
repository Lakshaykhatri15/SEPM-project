function showError(el, message) {
    el.textContent = message;
    el.style.display = "block";
}

function clearError(el) {
    el.textContent = "";
    el.style.display = "none";
}

function validateForm(title, subject, due_date) {
    const errors = [];
    if (!title) errors.push("Title is required.");
    else if (title.length > 200) errors.push("Title must be 200 characters or fewer.");
    if (!subject) errors.push("Subject is required.");
    else if (subject.length > 100) errors.push("Subject must be 100 characters or fewer.");
    if (!due_date) errors.push("Due date is required.");
    else if (!/^\d{4}-\d{2}-\d{2}$/.test(due_date)) errors.push("Due date must be in YYYY-MM-DD format.");
    else if (isNaN(new Date(due_date).getTime())) errors.push("Due date is not a valid date.");
    return errors;
}

async function submitForm(event) {
    event.preventDefault();
    const errorEl = document.getElementById("error-msg");
    clearError(errorEl);

    const title = document.getElementById("title").value.trim();
    const subject = document.getElementById("subject").value.trim();
    const description = document.getElementById("description").value.trim();
    const due_date = document.getElementById("due_date").value;

    const clientErrors = validateForm(title, subject, due_date);
    if (clientErrors.length > 0) {
        showError(errorEl, clientErrors.join(" "));
        return false;
    }

    const body = { title, subject, description: description || null, due_date };

    try {
        let url = "/assignments";
        let method = "POST";
        if (isEdit && assignmentId) {
            url = `/assignments/${assignmentId}`;
            method = "PUT";
        }
        const res = await fetch(url, {
            method,
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify(body),
        });
        if (!res.ok) {
            const err = await res.json();
            const detail = err.detail;
            if (Array.isArray(detail)) {
                showError(errorEl, detail.map(e => e.message).join(" "));
            } else if (typeof detail === "string") {
                showError(errorEl, detail);
            } else {
                showError(errorEl, "Something went wrong. Please check your input.");
            }
            return false;
        }
        window.location.href = "/";
    } catch (e) {
        showError(errorEl, "Network error. Please try again.");
    }
    return false;
}

async function toggleStatus(id) {
    const res = await fetch(`/assignments/${id}/status`, { method: "PATCH" });
    if (res.ok) window.location.reload();
}

async function deleteAssignment(id, title) {
    if (!confirm(`Delete "${title}"? This cannot be undone.`)) return;
    const res = await fetch(`/assignments/${id}`, { method: "DELETE" });
    if (res.ok) window.location.reload();
}
