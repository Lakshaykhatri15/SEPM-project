async function submitForm(event) {
    event.preventDefault();
    const errorEl = document.getElementById("error-msg");
    errorEl.style.display = "none";

    const title = document.getElementById("title").value.trim();
    const subject = document.getElementById("subject").value.trim();
    const description = document.getElementById("description").value.trim();
    const due_date = document.getElementById("due_date").value;

    if (!title || !subject || !due_date) {
        errorEl.textContent = "Title, Subject and Due Date are required.";
        errorEl.style.display = "block";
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
            const msg = err.detail;
            if (Array.isArray(msg)) {
                errorEl.textContent = msg.map(e => e.msg).join("; ");
            } else {
                errorEl.textContent = msg || "Something went wrong.";
            }
            errorEl.style.display = "block";
            return false;
        }
        window.location.href = "/";
    } catch (e) {
        errorEl.textContent = "Network error. Please try again.";
        errorEl.style.display = "block";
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
