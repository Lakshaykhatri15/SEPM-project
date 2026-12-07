# Ethical and Professional Responsibilities — TaskTrack

## 1. Ethics and Risk Table

| Area | Issue | Potential Impact | Mitigation | Evidence in Project |
|---|---|---|---|---|
| **Privacy & Consent** | Assignment details (titles, subjects, due dates) could reveal a student's academic routines, course load, or struggling areas if accessed by others. | Exposure of personal academic patterns; potential embarrassment or discrimination. | Collect only the minimum data needed (title, subject, due date, optional description). Use only fictional/demo data during development and demonstration. Do not collect names, student IDs, emails, or passwords. Store data locally only — no cloud transmission. | No authentication or personal data fields in `models.py`. Demo data used in all tests. `.gitignore` excludes the database file. |
| **Security** | Invalid input or exposed secrets could compromise the application or repository. SQL injection could allow data tampering. XSS could execute malicious scripts. | Data corruption, unauthorised data access, credential leakage, malicious code execution in the browser. | Use parameterised database queries (SQLAlchemy ORM — never raw SQL). Validate all input with Pydantic before it reaches the database. Jinja2 auto-escapes HTML output to prevent XSS. Never commit credentials, API keys, or `.env` files (enforced by `.gitignore`). No secrets are hardcoded anywhere in the codebase. | SQLAlchemy ORM in `crud.py`. Pydantic validation in `schemas.py`. XSS escaping verified by `test_workflow.py::test_special_chars_escaped_in_html`. `.gitignore` excludes `.env` and `*.db`. |
| **Accessibility & Fairness** | Users with visual impairments, motor disabilities, or those using assistive technology may be unable to use the application if it lacks accessible design. | Exclusion of users who rely on screen readers, keyboard navigation, or high-contrast displays. | Use semantic HTML with proper `<label>` elements for all form fields. Provide `aria-label` and `aria-describedby` attributes on interactive elements. Include a skip-to-content link for keyboard users. Ensure text meets WCAG AA contrast ratio (4.5:1 minimum). All interactive controls are keyboard-operable (Tab, Enter, Escape). | `<label for="...">` on every input in `form.html`. `aria-label` on every action button in `index.html`. `.skip-link` in `base.html`. `focus-visible` outlines in `style.css`. |
| **Intellectual Property** | Using code, libraries, templates, or assets without proper attribution violates licences and academic integrity policies. | Academic misconduct charges; legal liability; loss of marks. | Use only open-source libraries with permissive licences (MIT, BSD, Apache 2.0). Cite all external libraries in `requirements.txt` and the report's References section. Do not copy code from other students or projects without attribution. All templates and CSS are original work. | `requirements.txt` lists all dependencies. No copied templates or assets. All libraries are permissively licensed (FastAPI: MIT, SQLAlchemy: MIT, Jinja2: BSD, Pydantic: MIT). |
| **Accuracy & Safety** | Incorrect overdue logic could mislead students into thinking an assignment is not yet due when it has already passed, or vice versa. | Missed deadlines; incorrect prioritisation of work; student relies on wrong information. | Define the overdue rule precisely: `due_date < today AND status ≠ "Completed"`. Document the rule in the state transition explanation. Test exhaustively: due yesterday (Pending), due today (Pending), due tomorrow (Pending), due yesterday (Completed) — all verified in `test_overdue.py` (31 tests). | `crud.py:is_overdue()` implements the rule. `state_transition.md` documents it. `test_overdue.py` covers 9 date/status combinations at the unit level + 22 integration tests. |
| **Transparency & Accountability** | Users may not understand the application's limitations. Team members may claim work they did not perform. | Misplaced trust in the system; unfair credit distribution; academic integrity violations. | Document all assumptions, limitations, and known constraints in `assumptions.md` and the README. Clearly state in the README that this is a single-user, local-only demo. Use meaningful Git commits that reflect actual work by each team member. Maintain an honest Trello board with real task owners, dates, and statuses. Include a contribution log. | `assumptions.md` lists 7 assumptions and 5 constraints. `README.md` has a Limitations section. Git history shows real commits. Trello board tracks task ownership. |

## 2. Privacy and Data Protection

### Data collected
| Data Element | Sensitivity | Justification |
|---|---|---|
| title | Low | Needed to identify the assignment |
| subject | Low | Needed to categorise by course |
| description | Low | Optional context for the student |
| due_date | Low | Core functionality — deadline tracking |
| status | Low | Core functionality — completion tracking |
| created_at | Low | Audit/demo purposes |

### Data NOT collected
- Student name, email, or student ID
- Passwords or authentication tokens
- IP addresses or usage analytics
- Location data
- Device or browser fingerprints

### Data handling principles
1. **Minimisation:** Only data directly required for assignment tracking is collected.
2. **Local storage:** All data remains in a local SQLite file. No data is transmitted to any server or third party.
3. **Demo data:** All development and demonstration uses fictional data. No real student information is used.
4. **No retention policy needed:** The student controls their own data on their own machine.

## 3. Security Measures Summary

| Threat | OWASP Category | Mitigation | Layer |
|---|---|---|---|
| SQL Injection | A03:2021 Injection | SQLAlchemy ORM with parameterised queries | Data |
| Cross-Site Scripting (XSS) | A03:2021 Injection | Jinja2 auto-escaping on all template output | Presentation |
| Missing Input Validation | A03:2021 Injection | Pydantic schema validation on every endpoint | Application |
| Credential Exposure | A07:2021 Auth Failures | No credentials in codebase; `.gitignore` excludes `.env` | Configuration |
| Broken Access Control | A01:2021 Access Control | Single-user local app — no access control needed | Architecture |
| Security Misconfiguration | A05:2021 Misconfig | Pinned dependency versions in `requirements.txt` | Configuration |

## 4. Accessibility Compliance

| WCAG Criterion | Requirement | Implementation |
|---|---|---|
| 1.1.1 Non-text Content | Alternative text for non-text elements | `aria-label` on all buttons; badge text for status indicators |
| 1.3.1 Info and Relationships | Semantic structure conveyed programmatically | `<label for="...">` on all inputs; `<th scope="col">` on table headers; `<nav aria-label="...">` |
| 2.1.1 Keyboard | All functionality available via keyboard | All buttons, links, and form controls are Tab-navigable; skip link provided |
| 2.4.1 Bypass Blocks | Mechanism to skip repeated content | "Skip to main content" link in `base.html` |
| 2.4.7 Focus Visible | Keyboard focus indicator visible | `:focus-visible` outlines on all interactive elements in CSS |
| 3.3.1 Error Identification | Errors identified and described to user | `role="alert" aria-live="assertive"` on error container; field-level error messages |
| 1.4.3 Contrast | 4.5:1 contrast ratio for body text | Dark text (#1a1a2e) on light background (#f5f7fa); status badges use accessible colour pairs |

## 5. Professional Conduct

1. **Honest contribution:** Every team member contributes genuine work and can explain their submitted portion during the presentation. The Git commit history and Trello board reflect real individual contributions.

2. **No fabrication:** Commit history is not manufactured. Test results are not falsified. Screenshots and board states shown in the report and presentation are real.

3. **AI tool usage:** Any AI-generated material is reviewed, understood, and validated by the team before submission. Every team member can explain the submitted code, diagrams, and documentation.

4. **Academic integrity:** No code, text, or diagrams are copied from other teams or online sources without proper attribution. All external libraries are cited with their licence type.

5. **Responsible data handling:** Only fictional data is used. No attempt is made to collect real student information, even in testing.
