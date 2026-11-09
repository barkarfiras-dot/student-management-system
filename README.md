# Student Management System

A small web application that helps university staff register students, manage
courses and record grades. It is the software deliverable of **Practical Work 8 —
Integrated Agile Project Management with Git, GitHub, Scrum and ClickUp**
(Mohamed Khider University of Biskra, 4th-year Software Engineering).

## Features

| ID   | Feature                          | Sprint  |
| ---- | -------------------------------- | ------- |
| US01 | Register a student               | Sprint 1 |
| US03 | Enter grades                     | Sprint 1 |
| US05 | Manage courses                   | Sprint 1 |
| US04 | View a student's grade report    | Sprint 2 |
| US02 | Modify student information       | Sprint 2 |
| US06 | Search for a student             | Sprint 2 |

## Technology

- **Python 3.11+ / Flask 3** — server-side rendering with Jinja templates
- **SQLite** — single-file relational database (`instance/sms.sqlite`)
- **pytest** — automated tests
- Plain CSS — no build step, no JavaScript dependency

## Run it

```powershell
python -m pip install -r requirements.txt
python seed_demo.py            # optional: load demonstration data
python run.py                  # http://127.0.0.1:5000
```

The database schema is created automatically on first start. To recreate it
manually:

```powershell
python -m flask --app app init-db
```

## Tests

```powershell
python -m pytest -q
```

## Project layout

```
app.py            application factory and blueprint registration
db.py             SQLite connection helpers and CLI commands
schema.sql        tables: students, courses, grades
web/              one blueprint per Product Backlog item
templates/        Jinja templates
static/style.css  shared stylesheet
tests/            pytest suite
docs/             Scrum artefacts, report and demonstration
clickup/          ClickUp import file and setup guide
```

## Agile documentation

- `docs/01-product-vision.md` — product vision
- `docs/02-user-stories.md` — user stories
- `docs/03-product-backlog.md` — backlog, estimates, sprint allocation
- `docs/04-scrum-roles.md` — Scrum roles and responsibilities
- `docs/05-clickup-setup.md` — ClickUp workspace, statuses and tasks
- `docs/06-sprint-simulation.md` — planning, daily scrums, review, retrospective
- `docs/07-integration-report.md` — how Scrum, ClickUp, Git and GitHub fit together
- `docs/08-demonstration.md` — Sprint demonstration script
