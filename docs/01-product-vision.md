# 01 — Product Vision

## Vision statement

> **For** the administrative and teaching staff of a university department
> **who** need to keep track of students, courses and results,
> **the** Student Management System **is a** lightweight web application
> **that** centralises student records, course catalogues and grades in one
> simple interface.
> **Unlike** spreadsheets exchanged by e-mail, it keeps a single source of
> truth, prevents duplicated or inconsistent records, and lets every teacher
> find a student and that student's results in seconds.

## Target users

| User | Needs |
| ---- | ----- |
| **Administrator** (department secretariat) | Register students, correct their information, maintain the course catalogue |
| **Teacher** | Record grades for the courses they teach |
| **Student** | Consult personal results to monitor progress |
| **Any staff member** | Find a student quickly by number, name or e-mail |

## Product goals

1. **Single source of truth** — one database instead of scattered spreadsheets.
2. **Speed** — a student record or a grade is entered in under a minute.
3. **Reliability** — validation rules stop duplicate student numbers, scores
   outside 0–20, and duplicate grades for the same course and semester.
4. **Simplicity** — no training required; a clean, self-explanatory interface.

## Scope of the release (2 sprints)

**In scope**

- US01 Register a student
- US02 Modify student information
- US03 Enter grades
- US04 View a student's grade report
- US05 Manage courses
- US06 Search for a student

**Out of scope for this release**

- Authentication and role-based permissions (the application is used on a
  trusted departmental network during the practical work).
- Transcript export (PDF) and e-mail notifications.
- Multi-department / multi-tenant support.

## Success criteria

- All six user stories accepted by the Product Owner during the Sprint Review.
- Every feature covered by at least one automated test (`pytest`).
- A teacher can go from "student arrives at the desk" to "grade saved" using
  only the browser, without touching the database.
