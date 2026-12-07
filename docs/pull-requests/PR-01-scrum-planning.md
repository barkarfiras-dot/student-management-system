# PR #01 — Scrum artefacts, backlog and ClickUp configuration

| | |
| --- | --- |
| **Branch** | `docs/scrum-planning` → `main` |
| **Author** | Student A (Product Owner) |
| **Reviewer** | Student C (Developer) |
| **Opened** | 9 November 2026 |
| **Merged** | 10 November 2026 |
| **Merge commit** | `Merge pull request #1 from docs/scrum-planning` |

## What does this Pull Request deliver?

The Agile groundwork, committed before any code:

- `docs/01-product-vision.md` — vision, target users, in/out of scope, success criteria.
- `docs/02-user-stories.md` — six stories with Given/When/Then acceptance criteria
  and a traceability table (story → branch → PR).
- `docs/03-product-backlog.md` — ordered backlog, estimates, sprint allocation,
  Definition of Ready and Definition of Done.
- `docs/04-scrum-roles.md` — roles, responsibilities, ceremony ownership.
- `docs/05-clickup-setup.md`, `clickup/backlog-import.csv` — reproducible ClickUp
  workspace, statuses, custom fields and import mapping.
- `.github/pull_request_template.md` — the checklist every later PR uses.

## Review thread

> **Student C** · 9 Nov, 17:20
> The story table is clear. Two remarks.
> 1. US04 mentions "the weighted average" but the acceptance criteria do not say
>    *weighted by what*. Please make it explicit (credits).
> 2. The vision lists authentication nowhere. Since we will not implement it,
>    add an explicit **out of scope** section, otherwise the teacher will think
>    we forgot it.

> **Student A** (author) · 9 Nov, 18:05
> 1. Done — "weighted average out of 20 and the number of credits earned".
> 2. Added an *Out of scope* section: authentication, transcript PDF, e-mail
>    notifications, multi-department.
> Also fixed the estimate table: US03 is 8 points everywhere (it was 5 in the
> backlog draft).

> **Student C** · 10 Nov, 08:40
> Approved. The backlog is consistent with the stories and the CSV matches it row
> for row. Merging.

## Verification

- [x] Six stories, each with testable acceptance criteria
- [x] Story points identical in `02`, `03` and `clickup/backlog-import.csv`
- [x] Definition of Done mentions the PR review and the tests
