# PR #04 — US03 Enter grades

| | |
| --- | --- |
| **Branch** | `feature/grade-management` → `main` |
| **Author** | Student A (Product Owner) |
| **Reviewer** | Student B (Scrum Master) |
| **Opened** | 20 November 2026 |
| **Merged** | 21 November 2026 |
| **Merge commit** | `Merge pull request #4 from feature/grade-management` |
| **Story points** | 8 |

## What does this Pull Request deliver?

- `web/grades.py`: grade entry (`/grades/new`) and filterable list (`/grades?course_id=`)
  joining students, courses and grades.
- Score stored as a real number, displayed with two decimals and a Pass/Fail badge
  (pass mark 10/20).
- Validation: student and course must exist, score within 0–20, semester S1/S2.
- Duplicate rule: one grade per student, course and semester.
- Templates and six tests.

## Review thread

> **Student B** · 20 Nov, 10:20
> Nice join for the list. Blocking issue: I can record **two different grades for
> the same student in the same course** — the demo would look broken. The UNIQUE
> constraint exists in `schema.sql`, so we need the friendly check in the route.
>
> Also: French keyboards produce `16,5`. Does the score accept a comma?

> **Student A** (author) · 20 Nov, 11:05
> Comma: yes — `_read_form()` replaces `,` with `.` before parsing, and a test
> POSTs `"16,5"`. Duplicate rule added before the insert, with the message
> "A grade already exists for this student, this course and this semester."

> **Student B** · 20 Nov, 16:30
> Tested: second submission is rejected and the list still shows 15.00.
> The filter by course works. Approved — 21 tests green.

## Notes

The teacher-facing flow was demonstrated at Sprint Review 1: 16.5 → *Pass*,
25 → rejected, duplicate → rejected.
