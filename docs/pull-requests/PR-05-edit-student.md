# PR #05 — US02 Modify student information

| | |
| --- | --- |
| **Branch** | `feature/edit-student` → `main` |
| **Author** | Student C (Developer) |
| **Reviewer** | Student A (Product Owner) |
| **Opened** | 26 November 2026 |
| **Merged** | 27 November 2026 |
| **Merge commit** | `Merge pull request #5 from feature/edit-student` |
| **Story points** | 3 |

## What does this Pull Request deliver?

- `GET/POST /students/<id>/edit` reusing the registration form in edit mode,
  pre-filled with the current values.
- Uniqueness checks ignore the record being edited (a student may keep their own
  number and e-mail).
- "Modify" button on the student file; success message and redirect to the detail.
- Four additional tests.

## Review thread

> **Student A** · 26 Nov, 09:40
> The field-level behaviour is exactly what the acceptance criteria ask for.
> One bug: `students/form.html` still hard-codes `action="{{ url_for('students.create') }}"`.
> The edit page therefore posts to `/students/new` and creates a duplicate
> student instead of updating. Fix the action rather than duplicating the template.

> **Student C** (author) · 26 Nov, 11:15
> Fixed: the action is now
> `url_for('students.edit', student_id=student_id) if mode == 'edit' else url_for('students.create')`,
> and the route passes `student_id` also when it re-renders the form after a
> validation error (otherwise Jinja raised `UndefinedError` on the retry path).

> **Student A** · 26 Nov, 15:20
> Retested the error path: editing to an existing number of another student shows
> the error and keeps the original record. Approved.

## Definition of Done

- [x] Tests pass (`25 passed`)
- [x] Reviewed by the Product Owner against the acceptance criteria
- [x] ClickUp task updated with the PR link
