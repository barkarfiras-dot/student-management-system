# PR #03 — US05 Manage courses

| | |
| --- | --- |
| **Branch** | `feature/course-management` → `main` |
| **Author** | Student B (Scrum Master) |
| **Reviewer** | Student C (Developer) |
| **Opened** | 15 November 2026 |
| **Merged** | 16 November 2026 |
| **Merge commit** | `Merge pull request #3 from feature/course-management` |
| **Story points** | 5 |

## What does this Pull Request deliver?

- `web/courses.py`: catalogue (`/courses`), creation (`/courses/new`) and
  deletion (`POST /courses/<id>/delete`).
- Course codes normalised to upper case and unique; credits constrained to 1–10.
- Deletion refused when grades already reference the course.
- Templates `courses/list.html`, `courses/form.html`, and seven tests.

## Review thread

> **Student C** · 15 Nov, 15:00
> Two things before I approve:
> 1. Deleting a course that has grades would break the grade list. Either refuse
>    the deletion or cascade — refusing is the correct business rule here.
> 2. The delete action must be a `POST` form, not a link, so that a crawler or a
>    refresh cannot destroy data.

> **Student B** (author) · 15 Nov, 17:45
> Both applied: the route counts the grades and returns "cannot be deleted: N
> grade(s) are already recorded", and deletion is only reachable through a
> `POST` form with a confirmation dialog. Test
> `test_delete_is_refused_when_grades_exist` covers it.

> **Student C** · 16 Nov, 09:30
> The test inserts the grade through raw SQL, which also proves the database
> constraint works independently of the route. Approved.

## Definition of Done

- [x] Tests pass (`15 passed` at merge time)
- [x] Reviewed
- [x] Acceptance criteria demonstrated in Sprint Review 1 (deletion refused)
