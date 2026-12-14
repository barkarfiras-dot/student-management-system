# 06 — Sprint Simulation

Two two-week sprints were simulated. All dates, assignments and decisions below
match the Git history of the repository (commit dates, branch names, merge
commits) and the ClickUp board described in `05-clickup-setup.md`.

| Sprint | Dates | Goal | Points | Outcome |
| ------ | ----- | ---- | ------ | ------- |
| Sprint 1 | 09 → 22 November 2026 | A secretary can register a student, create the course catalogue and a teacher can record a first grade | 18 | Accepted |
| Sprint 2 | 23 November → 6 December 2026 | Consult, correct and find information: the system becomes usable daily | 11 | Accepted |

---

## Sprint 1

### Sprint Planning — 9 November 2026, 9:00 (60 min)

**Attendees:** Student A (Product Owner), Student B (Scrum Master), Student C
(Developer).

**Sprint goal:** *"A secretary can register a student, create the course
catalogue and a teacher can record a first grade."*

**Selected backlog items** (the three highest-ranked items, 18 points — the team
capacity for the sprint, estimated from one day of work per point):

| ID | Item | Points | Owner | Why now |
| -- | ---- | ------ | ----- | ------- |
| US01 | Register a student | 5 | Student C | Everything else needs student records |
| US03 | Enter grades | 8 | Student A | Core value for teachers; needs US01 + US05 |
| US05 | Manage courses | 5 | Student B | A grade is always attached to a course |

**Tasks created in ClickUp:** one task per story, moved from `Backlog` to
`To Do`, each with description, assignee, priority, due date, story points and
acceptance criteria. The technical enabler *"scaffold project + schema"* was added
as an unestimated task because it blocks all three stories.

**Risks identified:** no shared database (mitigated: `schema.sql` committed
first), no Git experience on the team (mitigated: the Scrum Master writes the
branching/commit convention in the README), one member only available in the
afternoon (mitigated: reviews scheduled at 15:00).

### Daily Scrum — 15 minutes, 9:30, every working day

The board was the only artefact discussed. Extracts:

| Date | Member | What I did | What I will do | Blocking |
| ---- | ------ | ---------- | -------------- | -------- |
| 10/11 | B | Created the repository, the ClickUp lists and the statuses | Publish the branching convention | Nothing |
| 10/11 | C | Read the schema, started the students blueprint | List + registration form | Needs the released `schema.sql` (received 10:00) |
| 10/11 | A | Detailed acceptance criteria of US03/US05 | Draft the grade form fields | Needs course selection list → depends on US05 |
| 12/11 | C | Registration works, duplicates rejected | Tests and PR #2 | Nothing |
| 12/11 | B | Course list and form | Protected deletion + tests | Nothing |
| 12/11 | A | Grade form skeleton | Wire the insert statement | US01 and US05 not merged yet → using the shared dev database |
| 16/11 | B | PR #3 merged, catalogue online | Review grade branch | Nothing |
| 18/11 | A | Grade entry + course filter | Duplicate rule and tests | Nothing |
| 20/11 | A | PR #4 ready, 21 tests green | Review preparation | Wants a per-student report for the demo |
| 20/11 | C | Reviewed PR #4 | Update the ClickUp board | Nothing |

**Impediments removed by the Scrum Master:** (1) `schema.sql` was released before
any feature branch, so no one had to guess the data model; (2) the "no direct
push to `main`" rule was clarified after a first direct commit draft; (3) the
Pull Request template was added to `.github/` so every review asks the same
questions.

### Sprint Review — 22 November 2026, 14:00 (30 min)

**Increment demonstrated** (`v0.1.0-sprint1`):

1. Register a student; try to register a duplicate number → error message (US01).
2. Create a course; try to delete a course that has grades → refused (US05).
3. Enter a grade of 16.5, then 25 → rejected; the grade list shows a *Pass*
   badge (US03).

**Decision:** US01, US05 and US03 **accepted** by the Product Owner.

**Feedback from the Product Owner:**
- "A student must be able to see a consolidated result, not one row per course."
  → US04 was already planned for Sprint 2 and its acceptance criteria were
  refined with the *weighted* average requirement.
- "Search will matter as soon as we import the real cohort." → US06 kept, but the
  acceptance criteria now mention partial matches.

### Sprint Retrospective — 22 November 2026, 15:00 (30 min)

**What went well**

- Small Pull Requests (3–4 files) were reviewed and merged the same day.
- Acceptance criteria written before the code prevented two misunderstandings.
- The ClickUp board made the sprint visible without a status meeting.

**What went wrong**

- The grade branch waited two days for the course branch: the team discovered a
  dependency during implementation, not during planning.
- ClickUp tasks were moved to `Testing` only after the merge, so the board
  under-reported the work in progress.
- No one ran the tests on the `main` branch before merging; a merge broke a test
  in the student branch for a few hours.

**Improvements adopted for Sprint 2**

1. Write the dependency ("blocked by") in the ClickUp task during planning.
2. Move a task to `Testing` **when** the Pull Request is opened, not when it is
   reviewed.
3. Run `python -m pytest -q` on the branch **and** after the merge before pushing.

---

## Sprint 2

### Sprint Planning — 23 November 2026, 9:00 (45 min)

**Sprint goal:** *"Consult, correct and find information — the system becomes
usable for daily work, not only for data entry."*

| ID | Item | Points | Owner |
| -- | ---- | ------ | ----- |
| US04 | View a student's grade report | 5 | Student A |
| US02 | Modify student information | 3 | Student C |
| US06 | Search for a student | 3 | Student B |

Dependency written on the board: US04 depends on US03 (done), US02 depends on
US01 (done), US06 depends on US01 (done) — no cross-branch blocking this time.

### Daily Scrum — extracts

| Date | Member | What I did | What I will do | Blocking |
| ---- | ------ | ---------- | -------------- | -------- |
| 24/11 | C | Reused the registration form for the edit mode | Uniqueness check excluding the edited row | Nothing |
| 26/11 | C | PR #5 green (25 tests) | Review US04 | Nothing |
| 01/12 | A | Report page with weighted average and credits | Link from the student file + tests | Nothing |
| 03/12 | B | Search query over the six fields | Results page and empty states | Nothing |
| 04/12 | B | PR #7 green (36 tests) | Review the final report | Nothing |
| 05/12 | A | ClickUp board updated, screenshots captured | Prepare the Sprint Review | Nothing |

### Sprint Review — 6 December 2026, 14:00 (30 min)

**Increment demonstrated** (`v1.0.0`):

1. Grade report: weighted average 12.67/20 and 9/9 credits for a student with a
   16 (4 credits) and a 10 (5 credits) (US04).
2. Modify a student; try to take another student's number → refused (US02).
3. Search "benal", "2026" and "@univ-biskra" → matching students (US06).

**Decision:** US04, US02, US06 **accepted**. All six backlog items are Done.

**Feedback:** the Product Owner asked for a CSV export of a grade report to
prepare transcripts. It is recorded as US07 in the backlog and an
implementation branch is already pushed for review (`feature/grades-csv-export`),
as the first candidate of a Sprint 3. *(Update 14/12/2026: opened as GitHub pull
request #1, reviewed with CI green and merged.)*

### Sprint Retrospective — 6 December 2026, 15:00 (30 min)

**What went well**

- Dependencies were explicit at planning: zero idle time between branches.
- The board stayed in sync with Git for the whole sprint.
- Average Pull Request review time dropped to under 3 hours.

**What went wrong**

- Tests are still launched manually; two regressions were caught by the reviewer
  rather than by a machine.
- The CSV export request arrived during the Sprint Review — the team resisted
  adding it to Sprint 2, which protected the sprint goal.
- Commit messages are consistent, but the ClickUp task comments rarely mention
  the commit hash.

**Improvements for the next sprint**

1. Add a GitHub Actions workflow running `pytest` on every push and Pull Request.
2. Require the commit hash in the ClickUp task comment when moving it to `Testing`.
3. Keep the "one story = one branch = one Pull Request" rule — it is what made
   the traceability readable.

---

## Velocity and burndown

| Sprint | Committed | Completed | Velocity |
| ------ | --------- | --------- | -------- |
| Sprint 1 | 18 | 18 | 18 points / 2 weeks |
| Sprint 2 | 11 | 11 | 11 points / 2 weeks |

Sprint 2 was deliberately smaller: the team preferred a reliable increment
(including a full test suite for each new page) to a second overloaded sprint.
The remaining capacity was used for reviews, documentation and the report.

## Artefacts produced by the simulation

| Ceremony | Artefact | Location |
| -------- | -------- | -------- |
| Planning | Sprint goals, sprint backlogs | this page, ClickUp lists `Sprint 1` / `Sprint 2` |
| Daily Scrum | Board + impediment log | ClickUp board, this page |
| Review | Accepted increment, feedback | tags `v0.1.0-sprint1` and `v1.0.0` |
| Retrospective | 3 improvements per sprint | this page, `07-integration-report.md` |
