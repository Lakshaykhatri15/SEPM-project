/* === Toast Notifications === */
function showToast(message, type = "success") {
    const container = document.getElementById("toast-container");
    if (!container) return;
    const toast = document.createElement("div");
    toast.className = `toast toast-${type}`;
    toast.innerHTML = `<span class="toast-icon">${type === "success" ? "✓" : "✗"}</span>${message}`;
    container.appendChild(toast);
    setTimeout(() => toast.remove(), 3200);
}

/* === Form Helpers === */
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
        if (typeof isEdit !== "undefined" && isEdit && typeof assignmentId !== "undefined" && assignmentId) {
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

/* === In-Place Status Toggle === */
async function toggleStatus(id, button) {
    try {
        const res = await fetch(`/assignments/${id}/status`, { method: "PATCH" });
        if (res.ok) {
            const data = await res.json();
            const row = button.closest("tr");
            row.className = data.is_overdue ? "overdue" : data.status === "Completed" ? "completed" : "";
            const badge = row.querySelector(".status-badge");
            badge.textContent = data.status;
            badge.className = `status-badge status-${data.status.toLowerCase()}`;
            if (data.status === "Pending") {
                button.innerHTML = "&#10003; Complete";
                button.setAttribute("aria-label", `Mark as completed: ${data.title}`);
            } else {
                button.innerHTML = "&#8634; Reopen";
                button.setAttribute("aria-label", `Reopen assignment: ${data.title}`);
            }
            const overdueBadge = row.querySelector(".badge-overdue");
            if (data.is_overdue && !overdueBadge) {
                const dateCell = row.querySelector(".date-cell");
                if (dateCell) {
                    dateCell.insertAdjacentHTML("afterend",
                        ' <span class="badge-overdue" role="status" aria-label="This assignment is overdue">OVERDUE</span>');
                }
            } else if (!data.is_overdue && overdueBadge) {
                overdueBadge.remove();
            }
            updateRelativeDates();
            showToast(`"${data.title}" marked as ${data.status}`);
        } else {
            showToast("Failed to update status", "error");
        }
    } catch {
        showToast("Network error", "error");
    }
}

/* === Delete with <dialog> === */
let deleteTargetId = null;

function openDeleteDialog(id, title) {
    const dialog = document.getElementById("delete-dialog");
    const nameEl = document.getElementById("dialog-assignment-name");
    if (!dialog || !nameEl) return;
    deleteTargetId = id;
    nameEl.textContent = title;
    dialog.showModal();
}

async function confirmDelete() {
    if (!deleteTargetId) return;
    const dialog = document.getElementById("delete-dialog");
    try {
        const res = await fetch(`/assignments/${deleteTargetId}`, { method: "DELETE" });
        if (res.ok) {
            const row = document.querySelector(`[data-action="delete"][data-id="${deleteTargetId}"]`);
            if (row) {
                const tr = row.closest("tr");
                if (tr) {
                    tr.style.opacity = "0";
                    tr.style.transition = "opacity 0.3s";
                    setTimeout(() => {
                        tr.remove();
                        const tbody = document.querySelector("tbody");
                        if (tbody && tbody.children.length === 0) {
                            window.location.reload();
                        }
                        const countEl = document.querySelector(".count");
                        if (countEl && tbody) {
                            const n = tbody.children.length;
                            countEl.textContent = `${n} assignment${n !== 1 ? "s" : ""}`;
                        }
                    }, 300);
                }
            }
            showToast("Assignment deleted");
        } else {
            showToast("Failed to delete assignment", "error");
        }
    } catch {
        showToast("Network error", "error");
    }
    deleteTargetId = null;
    if (dialog) dialog.close();
}

/* === Relative Dates === */
function updateRelativeDates() {
    document.querySelectorAll(".date-relative[data-due]").forEach(el => {
        const dueStr = el.getAttribute("data-due");
        const status = el.getAttribute("data-status");
        if (status === "Completed") { el.textContent = ""; return; }
        const due = new Date(dueStr + "T00:00:00");
        const today = new Date();
        today.setHours(0, 0, 0, 0);
        const diffMs = due - today;
        const diffDays = Math.round(diffMs / 86400000);
        el.classList.remove("due-soon", "overdue-text");
        if (diffDays < 0) {
            el.textContent = `${Math.abs(diffDays)} day${Math.abs(diffDays) !== 1 ? "s" : ""} overdue`;
            el.classList.add("overdue-text");
        } else if (diffDays === 0) {
            el.textContent = "Due today";
            el.classList.add("due-soon");
        } else if (diffDays === 1) {
            el.textContent = "Due tomorrow";
            el.classList.add("due-soon");
        } else if (diffDays <= 3) {
            el.textContent = `Due in ${diffDays} days`;
            el.classList.add("due-soon");
        } else if (diffDays <= 7) {
            el.textContent = `Due in ${diffDays} days`;
        } else {
            el.textContent = "";
        }
    });
}

/* === Search === */
function setupSearch() {
    const input = document.getElementById("search-input");
    if (!input) return;
    let timer;
    input.addEventListener("input", () => {
        clearTimeout(timer);
        timer = setTimeout(() => {
            const params = new URLSearchParams(window.location.search);
            if (input.value.trim()) {
                params.set("search", input.value.trim());
            } else {
                params.delete("search");
            }
            window.location.search = params.toString();
        }, 400);
    });
}

/* === Subject Filter === */
function setupSubjectFilter() {
    const select = document.getElementById("subject-filter");
    if (!select) return;
    select.addEventListener("change", () => {
        const params = new URLSearchParams(window.location.search);
        if (select.value) {
            params.set("subject", select.value);
        } else {
            params.delete("subject");
        }
        window.location.search = params.toString();
    });
}

/* === Sortable Columns === */
function setupSortableColumns() {
    document.querySelectorAll("th.sortable").forEach(th => {
        th.addEventListener("click", () => {
            const sortKey = th.getAttribute("data-sort");
            const params = new URLSearchParams(window.location.search);
            const currentSort = params.get("sort") || "due_date";
            const currentDir = params.get("dir") || "asc";
            params.set("sort", sortKey);
            if (sortKey === currentSort) {
                params.set("dir", currentDir === "asc" ? "desc" : "asc");
            } else {
                params.set("dir", "asc");
            }
            window.location.search = params.toString();
        });
    });
}

/* === Event Delegation for Action Buttons === */
function setupActionButtons() {
    document.addEventListener("click", (e) => {
        const toggleBtn = e.target.closest("[data-action='toggle']");
        if (toggleBtn) {
            e.preventDefault();
            toggleStatus(toggleBtn.dataset.id, toggleBtn);
            return;
        }
        const deleteBtn = e.target.closest("[data-action='delete']");
        if (deleteBtn) {
            e.preventDefault();
            openDeleteDialog(deleteBtn.dataset.id, deleteBtn.dataset.title);
            return;
        }
    });

    const cancelBtn = document.getElementById("dialog-cancel");
    const confirmBtn = document.getElementById("dialog-confirm");
    const dialog = document.getElementById("delete-dialog");
    if (cancelBtn) cancelBtn.addEventListener("click", () => dialog && dialog.close());
    if (confirmBtn) confirmBtn.addEventListener("click", confirmDelete);
}

/* === Init === */
document.addEventListener("DOMContentLoaded", () => {
    updateRelativeDates();
    setupSearch();
    setupSubjectFilter();
    setupSortableColumns();
    setupActionButtons();
});
