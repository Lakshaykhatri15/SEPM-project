# Problem Statement

## Problem Identification

Students managing academic assignments often face difficulty keeping track of multiple deadlines spread across different courses. Assignment details and due dates can be scattered across handwritten notes, messaging apps, emails, and learning management systems, making it easy to overlook pending work or miss deadlines. Without a centralised and simple tracking tool, students may lose visibility over what is due, what is overdue, and what has been completed.

## Objectives

1. Provide a simple, single-user web application where a student can record assignments with a title, subject, optional description, and due date.
2. Allow the student to view all saved assignments, clearly showing each assignment's status (Pending or Completed) and whether it is overdue.
3. Enable the student to edit, delete, and change the status of assignments.
4. Automatically identify overdue assignments based on the due date and current date.
5. Validate all user input and reject incomplete or invalid data with helpful error messages.
6. Persist all assignment data in a local SQLite database so records survive application restarts.

## Stakeholders

| Stakeholder | Role | Interest |
|---|---|---|
| Student (primary user) | End user of the application | Needs a straightforward way to track assignments and deadlines |
| Development team | Builds and tests the application | Responsible for delivering a working system with proper documentation |
| Course instructor | Evaluates the project | Assesses the software engineering process, deliverables, and working system |

## Scope

### In Scope

- Create, read, update, and delete (CRUD) operations for assignments.
- Status management: toggle between Pending and Completed.
- Overdue detection: highlight assignments whose due date has passed and are not completed.
- Filtering assignments by status (All, Pending, Completed).
- Input validation on both client side and server side.
- Data persistence using SQLite.
- Local deployment for demonstration purposes.

### Out of Scope

- AI features, chatbots, or recommendation systems.
- Email, push notifications, calendar synchronisation, or reminders.
- Multi-user collaboration, teacher/admin portals, or role-based permissions.
- Mobile applications, payment features, or external API integrations.
- Complex authentication or collection of real student credentials.
- Charts, gamification, file uploads, or features beyond the core workflow.

## Assumptions

1. The application will be used by a single student on a local machine.
2. Only sample/demo data will be used during development and demonstration — no real personal data.
3. A modern web browser (Chrome, Firefox, Safari, Edge) will be available.
4. Python 3.10+ and pip are installed on the demonstration machine.
5. The SQLite database file stored locally is sufficient; no remote database server is needed.
6. The application does not need to handle concurrent users or high traffic.
7. The instructor does not require hosted/cloud deployment unless stated otherwise.
