# PR #09 — US07 Export a grade report to CSV (**open**)

| | |
| --- | --- |
| **Branch** | `feature/grades-csv-export` → `main` |
| **Author** | Student C (Developer) |
| **Reviewer** | not assigned yet |
| **Opened** | 8 December 2026 |
| **Status** | **Open** — waiting for review, first candidate of Sprint 3 |

## Origin

This item comes from the Sprint 2 Retrospective and from the Product Owner's
feedback at the Sprint Review: *"give me the report as a file, I prepare
transcripts in Excel."* It is **not** part of Sprint 2 — the team protected the
sprint goal — and is recorded as US07 at the top of the backlog for Sprint 3.

## What does this Pull Request deliver?

- `GET /grades/report.csv?student_id=N`: the same data as the grade report,
  served as a CSV attachment (`text/csv`, UTF-8 with BOM so that Excel opens
  accented names correctly).
- "Download CSV" button on the report page.
- Three tests: headers, content of the rows, and the unknown student case.

## Acceptance criteria (proposed)

- The file contains one line per grade: code, title, credits, semester, score,
  result.
- The average and earned credits are repeated in the last two lines.
- A student without grades produces a file with headers only (no exception).

## Review checklist

- [ ] `python -m pytest -q` green (39 tests expected)
- [ ] Reviewed by a second team member
- [ ] Merge in Sprint 3, then task US07 → `Done`

> This Pull Request is intentionally left **open** so that the GitHub repository
> shows the review workflow live. Open it on GitHub, review it, merge it, then
> `git pull` to bring the merge commit back into the local `main`.
