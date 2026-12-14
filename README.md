# Student Management System

A small, complete web application that lets university staff **register students,
manage courses, record grades, consult a student's results, search for a student
and export a grade report** — the software deliverable of Practical Work 8
(*Integrated Agile Project Management with Git, GitHub, Scrum and ClickUp*,
Mohamed Khider University of Biskra, 4th-year Software Engineering, 2026/2027).

**GitHub repository:** https://github.com/barkarfiras-dot/student-management-system
[![CI](https://github.com/barkarfiras-dot/student-management-system/actions/workflows/ci.yml/badge.svg)](https://github.com/barkarfiras-dot/student-management-system/actions/workflows/ci.yml)
— the practical-work deliverables are listed at the bottom of this page; see
[`GITHUB_SETUP.md`](GITHUB_SETUP.md) to publish and verify.

![Dashboard](docs/screenshots/01-dashboard.png)

## Features

| ID | User story | Sprint | Implementation |
| -- | ---------- | ------ | -------------- |
| US01 | Register a student | 1 | `web/students.py` · `/students/new` |
| US03 | Enter grades | 1 | `web/grades.py` · `/grades/new` |
| US05 | Manage courses | 1 | `web/courses.py` · `/courses` |
| US04 | View a student's grade report | 2 | `/grades/report` (weighted average) |
| US02 | Modify student information | 2 | `/students/<id>/edit` |
| US06 | Search for a student | 2 | `web/search.py` · `/search` |
| US07 | Export a grade report to CSV | 3 | `web/grades.py` · `/grades/report.csv` |

Business rules enforced by the application **and** by the database schema:
unique student number and e-mail, unique course code, scores between 0 and 20,
one grade per student/course/semester, and no deletion of a course that already
has grades.

## Quick start

```powershell
python -m pip install -r requirements.txt
python seed_demo.py        # optional: 4 students, 3 courses, 5 grades
python run.py              # http://127.0.0.1:5000
```

The SQLite schema is created automatically on first start
(`instance/sms.sqlite`). To recreate it by hand:
`python -m flask --app app init-db`.

## Tests

```powershell
python -m pytest -q        # 40 tests
```

The suite covers every user story: registration and its uniqueness rules, course
creation and protected deletion, grade range and duplicate rules, the weighted
average of the report, the edit flow and the search behaviour.

## Screenshots

| | |
| --- | --- |
| **Students** — list and registration | **Student file** with actions |
| ![Students](docs/screenshots/02-students-list.png) | ![Student detail](docs/screenshots/04-student-detail.png) |
| **Grades** — filterable list | **Grade report** — weighted average, credits |
| ![Grades](docs/screenshots/07-grades-list.png) | ![Grade report](docs/screenshots/08-grade-report.png) |
| **Grade entry** — validation included | **Search** — partial matches |
| ![Grade entry](docs/screenshots/06-grade-entry.png) | ![Search](docs/screenshots/09-search.png) |

More: [`03-register-form.png`](docs/screenshots/03-register-form.png) ·
[`05-courses.png`](docs/screenshots/05-courses.png)

## Architecture

```
app.py            application factory, blueprint registration
db.py             SQLite connection helpers, schema initialisation, init-db CLI
schema.sql        students, courses, grades (+ indexes, CHECK and UNIQUE rules)
web/
  dashboard.py    "/" statistics and latest students
  students.py     US01 + US02
  courses.py      US05
  grades.py       US03 + US04
  search.py       US06
templates/        Jinja layout, one folder per feature area
static/style.css  single stylesheet, no build step, no JavaScript framework
tests/            pytest suite with an isolated temporary database per test
```

Each backlog item is a Flask **blueprint**, which is what allowed one branch and
one Pull Request per story with almost no merge conflict.

## Agile documentation

| Document | Content |
| -------- | ------- |
| [`docs/01-product-vision.md`](docs/01-product-vision.md) | Vision, users, scope, success criteria |
| [`docs/02-user-stories.md`](docs/02-user-stories.md) | 7 stories, acceptance criteria, traceability |
| [`docs/03-product-backlog.md`](docs/03-product-backlog.md) | Ordered backlog, points, sprints, DoR/DoD |
| [`docs/04-scrum-roles.md`](docs/04-scrum-roles.md) | Product Owner, Scrum Master, Developer |
| [`docs/05-clickup-setup.md`](docs/05-clickup-setup.md) | ClickUp workspace, statuses, custom fields, import |
| [`docs/06-sprint-simulation.md`](docs/06-sprint-simulation.md) | Planning, Daily Scrums, Reviews, Retrospectives |
| [`docs/07-integration-report.md`](docs/07-integration-report.md) | **Report:** how Scrum, ClickUp, Git and GitHub were integrated — also as [PDF](docs/07-integration-report.pdf) |
| [`docs/08-demonstration.md`](docs/08-demonstration.md) | 8-minute demonstration script |
| [`docs/pull-requests/`](docs/pull-requests/) | Description and review thread of PR #1 → #9 |
| [`clickup/backlog-import.csv`](clickup/backlog-import.csv) | Importable ClickUp backlog + ceremonies |
| [`GITHUB_SETUP.md`](GITHUB_SETUP.md) | How to publish, invite, protect `main`, open the live PR |

## Sprint summary

| Sprint | Dates | Goal | Points | Result |
| ------ | ----- | ---- | ------ | ------ |
| 1 | 09 → 22 Nov 2026 | Register, create the catalogue, record a first grade | 18 | `v0.1.0-sprint1` accepted |
| 2 | 23 Nov → 6 Dec 2026 | Consult, correct and find information | 11 | `v1.0.0` accepted |

**Roles (placeholders):** Student A — Product Owner · Student B — Scrum Master ·
Student C — Developer. `GITHUB_SETUP.md` §1 explains how to replace them with the
real members (and rewrite the authors with a `.mailmap`).

## Git history at a glance

```text
main
 ├── docs/scrum-planning        → PR #1  (Agile artefacts, ClickUp)
 ├── feature/student-registration → PR #2 (US01)
 ├── feature/course-management   → PR #3 (US05)
 ├── feature/grade-management    → PR #4 (US03)  → tag v0.1.0-sprint1
 ├── feature/edit-student        → PR #5 (US02)
 ├── feature/view-grades         → PR #6 (US04)
 ├── feature/student-search      → PR #7 (US06)  → tag v1.0.0
 ├── docs/final-report           → PR #8 (sprint log, report, demo)
 └── feature/grades-csv-export   → GitHub PR #1 (US07, merged)
```

- 30 typed commits (`feat`, `fix`, `test`, `docs`, `chore`, `ci`) + 9 merge commits (39 in total).
- Every merge uses `--no-ff` and references its Pull Request, so
  `git log --merges --oneline` lists the accepted increments.
- `.gitignore` keeps the database, the virtual environment and caches out of the
  history.

## Deliverables of Practical Work 8

| # | Deliverable | Status |
| - | ----------- | ------ |
| 1 | ClickUp project with backlog and sprints | Rebuildable from `clickup/` + `docs/05` |
| 2 | ≥ 6 user stories | 7, with acceptance criteria |
| 3 | Scrum role assignment | `docs/04` |
| 4 | GitHub repository link | see top of this file |
| 5 | ≥ 3 meaningful commits | 30 typed + 9 merges (39 in total) |
| 6 | ≥ 2 branches | 10: `main` + 9 work branches |
| 7 | ≥ 1 Pull Request | 9 merged: 8 documented sprint PRs + GitHub PR #1 (US07, CI green) |
| 8 | Sprint demonstration | `docs/08` + `docs/screenshots/` |
| 9 | Integration report | `docs/07` |
| 10 | Software application | this repository |

## Licence

Academic work — Mohamed Khider University of Biskra, 2026/2027.
