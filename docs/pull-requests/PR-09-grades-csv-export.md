# PR #09 — US07 Export a grade report to CSV (merged)

| | |
| --- | --- |
| **Branch** | `feature/grades-csv-export` → `main` |
| **Author** | Student C (Developer) |
| **Reviewer** | not assigned (solo demonstration of the workflow) |
| **Opened** | 8 December 2026 |
| **Status** | **Merged** — GitHub pull request **#1**, 14/12/2026, CI green (40 tests), merge commit `0199d02` |

## Origin

This item comes from the Sprint 2 Retrospective and from the Product Owner's
feedback at the Sprint Review: *"give me the report as a file, I prepare
transcripts in Excel."* It is **not** part of Sprint 2 — the team protected the
sprint goal — and was recorded as US07 at the top of the backlog for Sprint 3,
then delivered and merged as GitHub pull request **#1**.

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

## Outcome

- [x] `python -m pytest -q` green (40 tests)
- [x] CI workflow green on the branch and on `main`
- [x] Merged into `main` on GitHub as **pull request #1** (14/12/2026)
- [x] ClickUp task US07 → `Done`

> The branch was pushed first, the PR opened from `feature/grades-csv-export`
> into `main`, and merged with a merge commit after the CI run. The merge commit
> was then pulled back into the local `main` (see `GITHUB_SETUP.md` §6).
