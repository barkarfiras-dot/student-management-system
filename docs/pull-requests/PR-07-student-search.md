# PR #07 — US06 Search for a student

| | |
| --- | --- |
| **Branch** | `feature/student-search` → `main` |
| **Author** | Student B (Scrum Master) |
| **Reviewer** | Student A (Product Owner) |
| **Opened** | 4 December 2026 |
| **Merged** | 5 December 2026 |
| **Merge commit** | `Merge pull request #7 from feature/student-search` |
| **Story points** | 3 |

## What does this Pull Request deliver?

- `web/search.py` + `templates/search/results.html`: search over student number,
  first name, last name, e-mail and both "first last" / "last first" combinations.
- Queries shorter than two characters are ignored with an explanation.
- Explicit "no result" state; results link to the student file.
- Seven tests including case-insensitivity and the navigation entry.

## Review thread

> **Student A** · 4 Dec, 10:05
> The acceptance criteria are met and the "two characters" rule avoids dumping
> the whole cohort. Two points:
> 1. `LIKE` treats `%` and `_` as wildcards. Typing `%` currently returns every
>    student. Escaping would be more correct.
> 2. Add a test that proves the search is case-insensitive (`BENALI`).

> **Student B** (author) · 4 Dec, 14:20
> 2. Added `test_search_is_case_insensitive`. SQLite `LIKE` is already
>    case-insensitive for ASCII, the test documents it.
> 1. I agree, but escaping changes the SQL for a marginal case. Recorded as a
>    Sprint 3 improvement rather than delaying the increment — the Product Owner
>    accepted the trade-off.

> **Student A** · 5 Dec, 09:30
> Accepted trade-off, noted in the retrospective ("escape LIKE wildcards").
> Approved, 36 tests green.

## Definition of Done

- [x] Tests pass (`36 passed`)
- [x] Reviewed
- [x] Demonstrated at Sprint Review 2
