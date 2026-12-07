# PR #02 — US01 Register a student

| | |
| --- | --- |
| **Branch** | `feature/student-registration` → `main` |
| **Author** | Student C (Developer) |
| **Reviewer** | Student B (Scrum Master) |
| **Opened** | 12 November 2026 |
| **Merged** | 13 November 2026 |
| **Merge commit** | `Merge pull request #2 from feature/student-registration` |
| **Story points** | 5 |

## What does this Pull Request deliver?

- New blueprint `web/students.py` (`/students`, `/students/new`, `/students/<id>`).
- Templates `students/list.html`, `students/form.html`, `students/detail.html`.
- Required-field, e-mail format and study-year validation, with the submitted
  values preserved when the form is displayed again.
- Eight tests in `tests/test_students.py`.

## How to test it

```powershell
python -m pytest -q                       # 8 passed
python run.py                             # then open http://127.0.0.1:5000/students
```

1. Register `2026001 / Amina / Benali / amina.benali@univ-biskra.dz`.
2. Submit the same number again → error message, no second row.
3. Open the student detail page.

## Review thread

> **Student B** · 12 Nov, 10:15
> Works, but the duplicate case is not handled: `student_number` is UNIQUE in
> SQLite, so a second registration raises `IntegrityError` and the user gets a
> **500**. The application must check uniqueness *before* inserting and show a
> readable message. Same for the e-mail.

> **Student C** (author) · 12 Nov, 11:30
> Fixed in `feat(students): reject duplicate student numbers and e-mails`.
> `_validate()` now queries for an existing number/e-mail and accepts an optional
> `student_id` so that the rule can be reused by the edit form in Sprint 2.

> **Student B** · 12 Nov, 14:10
> The error message includes the conflicting number, good UX.
> One request: a test for an unknown student id (`/students/42`) — the redirect
> branch is not covered.

> **Student C** · 12 Nov, 16:40
> Added `test_unknown_student_redirects_to_the_list`. 8 tests, all green.

> **Student B** · 13 Nov, 09:05
> Approved. Done criteria met: merged, tests green, task moved to `Done` after
> the Sprint Review demonstration.

## Definition of Done

- [x] Tests pass (`8 passed`)
- [x] Reviewed by another team member
- [x] ClickUp task `US01` → `Testing` (PR link) → `Done` (merge hash)
- [x] No database file committed
