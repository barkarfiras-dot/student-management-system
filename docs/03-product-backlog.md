# 03 — Product Backlog

The backlog is ordered by the Product Owner (highest business value first). Each
item is estimated in story points during Sprint Planning, and is only pulled into
a sprint when it satisfies the *Definition of Ready*.

## Ordered backlog

| Rank | ID | Product Backlog Item | Priority | Points | Sprint | Status |
| ---- | -- | -------------------- | -------- | ------ | ------ | ------ |
| 1 | US01 | Add / register a student | High | 5 | Sprint 1 | Done |
| 2 | US03 | Add grades | High | 8 | Sprint 1 | Done |
| 3 | US05 | Manage courses | Medium | 5 | Sprint 1 | Done |
| 4 | US04 | View a student's grade report | High | 5 | Sprint 2 | Done |
| 5 | US02 | Modify student information | Medium | 3 | Sprint 2 | Done |
| 6 | US06 | Search for a student | Low | 3 | Sprint 2 | Done |

**Total effort:** 29 story points — **Sprint 1:** 18 points · **Sprint 2:** 11 points.

> **Raised after Sprint 2.** At the Sprint Review the Product Owner asked for a
> CSV export of a grade report. It became **US07** (Medium, 5 points), added to
> the top of the backlog for Sprint 3 and delivered as GitHub pull request #1
> (merged 14/12/2026, CI green). The two sprint commitments above stay at 29
> points; with US07 the delivered effort is **34 points**.

> The backlog order is *not* the development order: Sprint 1 deliberately starts
> with the two stories that create data (students, grades) because every other
> feature depends on them.

## Estimation rationale

| ID | Why this estimate |
| -- | ----------------- |
| US01 | New table access, form, validation of two unique fields, tests (5) |
| US03 | Depends on two other entities, score-range and duplicate validation, badges (8) |
| US05 | Straightforward CRUD, but protected deletion needs a business rule (5) |
| US04 | Read-only aggregation (weighted average, credits) and a new page (5) |
| US02 | Reuses the registration form with a different mode and uniqueness checks (3) |
| US06 | Single SQL query plus a results template (3) |

## Definition of Ready

A backlog item can enter a sprint only when it has:

1. a user story in the *As a … I want … so that …* format;
2. explicit, testable acceptance criteria;
3. an estimate agreed by the team;
4. no unresolved dependency on an unfinished item.

## Definition of Done

An item is *Done* only when:

1. the code is on a feature branch and reviewed through a Pull Request;
2. the Pull Request is approved by a second team member and merged into `main`;
3. automated tests pass (`python -m pytest -q`);
4. acceptance criteria are demonstrated to the Product Owner at the Sprint Review;
5. the ClickUp task is moved to **Done** and linked to the Pull Request.

## Sprint allocation

**Sprint 1 — 9 → 22 November 2026 (18 points)**

| ID | Item | Assignee | Status |
| -- | ---- | -------- | ------ |
| US01 | Register a student | Student C (Developer) | Done |
| US03 | Enter grades | Student A (Product Owner) | Done |
| US05 | Manage courses | Student B (Scrum Master) | Done |

Sprint goal: *"A secretary can register a student, create the course catalogue
and a teacher can record a first grade."*

**Sprint 2 — 23 November → 6 December 2026 (11 points)**

| ID | Item | Assignee | Status |
| -- | ---- | -------- | ------ |
| US04 | View grades | Student A (Product Owner) | Done |
| US02 | Modify student | Student C (Developer) | Done |
| US06 | Search student | Student B (Scrum Master) | Done |

Sprint goal: *"Consult, correct and find information — the system becomes usable
for daily work, not only for data entry."*

## Backlog refinement notes

- US06 was ranked **Low** by the Product Owner: the list page already supports
  scanning a few dozen students, so search is a comfort feature.
- No item was removed during the two sprints; the scope stayed stable, which is
  what allowed both sprint goals to be met.
