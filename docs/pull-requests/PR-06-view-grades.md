# PR #06 — US04 View a student's grade report

| | |
| --- | --- |
| **Branch** | `feature/view-grades` → `main` |
| **Author** | Student A (Product Owner) |
| **Reviewer** | Student C (Developer) |
| **Opened** | 1 December 2026 |
| **Merged** | 2 December 2026 |
| **Merge commit** | `Merge pull request #6 from feature/view-grades` |
| **Story points** | 5 |

## What does this Pull Request deliver?

- `/grades/report?student_id=N`: all grades of a student with course, teacher,
  credits, semester, score and Pass/Fail badge.
- Summary cards: **weighted average** out of 20, number of grades, earned credits
  (`score ≥ 10`).
- Explicit empty state when the student has no grade; selector for another student.
- Direct link from the student file and from the main navigation.
- Four report tests, including the weighted-average computation.

## Review thread

> **Student C** · 1 Dec, 14:10
> Please confirm the average is **weighted by credits**, not the arithmetic mean:
> with 16/4 credits and 10/5 credits the report must show 12.67, not 13.
> The empty state is good. One more thing: make the report reachable from the
> student file — a student's results should be one click from the student.

> **Student A** (author) · 1 Dec, 15:35
> Weighted: `sum(score × credits) / sum(credits)` = (64 + 50) / 9 = **12.67**, and
> the test asserts exactly that string. Added the "Grade report" button on the
> student file and a navigation entry.

> **Student C** · 2 Dec, 09:15
> Approved. 29 tests green. Note for Sprint 3: a student with a failed course
> still counts the credits in the denominator — correct for an average, worth a
> comment in the code if it is revisited.

## Definition of Done

- [x] Tests pass (`29 passed`)
- [x] Reviewed
- [x] Demonstrated at Sprint Review 2 (12.67 / 20, 9 of 9 credits)
