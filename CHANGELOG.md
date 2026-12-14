# Changelog

All notable changes to TaskTrack are documented in this file.

## [1.1.0] — 2026-12-14

### Added
- Dark mode support (auto-detects system preference)
- Search box — filter assignments by title or subject
- Subject dropdown filter
- Sortable table columns (title, subject, due date, status)
- Relative due dates ("Due in 3 days", "2 days overdue")
- Due-soon visual indicator for assignments due within 3 days
- Toast notifications for status toggle and delete actions
- Accessible `<dialog>` delete confirmation (replaces browser `confirm()`)
- In-place status toggle without full page reload
- Mobile card layout for small screens
- `/health` endpoint for readiness checks
- `scripts/seed.py` with 12 realistic sample assignments
- GitHub Actions CI workflow (pytest + ruff)
- Friendly HTML 404 page
- `requirements-dev.txt` for development dependencies
- `CHANGELOG.md`

### Fixed
- XSS vulnerability in delete button (switched from inline `onclick` to data attributes + event delegation)
- Removed `uvloop` from requirements (not available on Windows)

### Changed
- Complete UI redesign with CSS custom properties, improved contrast, and professional SaaS styling
- Responsive layout with mobile breakpoint at 768px
- Updated README with badges and professional formatting

## [1.0.0] — 2026-12-13

### Added
- Core CRUD operations for assignments (create, read, update, delete)
- Status management (Pending / Completed toggle)
- Overdue detection (computed property, not a stored status)
- Input validation with friendly error messages
- Accessible HTML with ARIA labels, skip-link, keyboard navigation
- 150 automated tests across 5 test files
- Full documentation: requirements, planning, diagrams, ethics
- PlantUML diagrams: DFD 0/1/2, sequence, architecture, process model, Gantt chart
