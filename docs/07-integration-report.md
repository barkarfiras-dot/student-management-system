# 07 — Report: Integrating Scrum, ClickUp, Git and GitHub

**Module:** Agile management methods · **Practical Work 8**
**Product:** Student Management System (Flask + SQLite)
**Team:** Student A (Product Owner), Student B (Scrum Master), Student C (Developer)
**Period:** 9 November → 6 December 2026 — two two-week sprints

---

## 1. Purpose of the report

The practical work asked for an Agile project that is *managed* with Scrum,
*planned and monitored* with ClickUp, *versioned* with Git and *collaborated on*
with GitHub. This report explains how the four were connected in practice, using
the Student Management System as the single thread: the same six user stories
appear in the backlog, on the ClickUp board, as Git branches, as Pull Requests
and finally as merged commits on `main`.

## 2. Scrum: the process that organised the work

Scrum provided the **rhythm** and the **decision rules** that the other three
tools had to follow.

| Scrum element | How it was applied |
| ------------- | ------------------ |
| **Roles** | Product Owner (priority and acceptance), Scrum Master (process, board, impediments), Developer (design and code). Each member also implemented stories — made explicit so that nobody approved their own Pull Request. |
| **Product Vision** | `docs/01-product-vision.md` — a single, user-centred paragraph, used to arbitrate scope discussions. |
| **User stories** | Six stories in *As a … I want … so that …* form, each with **acceptance criteria** written as Given/When/Then (`docs/02-user-stories.md`). |
| **Product Backlog** | Ordered by business value, estimated in story points (5, 8, 5, 5, 3, 3 = 29 points), split into two sprints (`docs/03-product-backlog.md`). |
| **Sprint** | Two weeks, a written sprint goal, a committed sprint backlog, a fixed scope. |
| **Ceremonies** | Planning (60/45 min), Daily Scrum (15 min at 9:30), Review (30 min) and Retrospective (30 min) — logged in `docs/06-sprint-simulation.md`. |
| **Definition of Done** | Code reviewed and merged, tests green, acceptance criteria demonstrated, ClickUp task moved to `Done`. This single definition is what binds Scrum to Git and GitHub. |

**Effect observed:** the Definition of Done is the hinge of the whole integration —
an item is only *Done* when it is merged, which prevents the classic student
pattern of "code on my laptop, so it's finished".

## 3. ClickUp: the visible plan and the single source of truth for status

ClickUp hosted the **workspace `Student Management System`**, a space
`Agile Delivery`, two sprint folders and three lists (`Product Backlog`,
`Sprint 1`, `Sprint 2`). The five statuses **Backlog → To Do → In Progress →
Testing → Done** were not decorative: each transition had an entry criterion
tied to Git.

| Status | Entry criterion | Git/GitHub evidence |
| ------ | --------------- | ------------------- |
| `Backlog` | Story written and estimated | — |
| `To Do` | Committed at Sprint Planning | — |
| `In Progress` | Feature branch created | branch name pasted in the `Git Branch` field |
| `Testing` | Pull Request opened | PR URL pasted in the `Pull Request` field |
| `Done` | Pull Request merged, tests green | merge commit hash in a task comment |

Custom fields (`Story Points`, `Sprint`, `Acceptance Criteria`, `Git Branch`,
`Pull Request`) turned each task into a **traceability record**: from the board it
is possible to reach the branch and the review of the story in two clicks. The
Board view grouped by status was the only screen used during the Daily Scrum, and
the Table view produced the evidence for the Sprint Review.

Because ClickUp is a SaaS tool and the project must stay reproducible offline, the
whole configuration is also stored in the repository
(`clickup/backlog-import.csv` + `docs/05-clickup-setup.md`): the board can be
rebuilt in a few minutes, which is exactly the "single source of truth" property
expected from an Agile planning tool.

## 4. Git: local version control of the application

Git was used for more than copying files — it was used to **isolate** work and to
**explain** it.

**Branching model** — a light GitHub-flow: `main` is always demonstrable, one
branch per backlog item, short-lived branches merged within 1–3 days.

```
main
 ├── docs/scrum-planning        → PR #1   (vision, stories, backlog, roles, ClickUp)
 ├── feature/student-registration → PR #2 (US01)
 ├── feature/course-management   → PR #3 (US05)
 ├── feature/grade-management    → PR #4 (US03)   → tag v0.1.0-sprint1
 ├── feature/edit-student        → PR #5 (US02)
 ├── feature/view-grades         → PR #6 (US04)
 ├── feature/student-search      → PR #7 (US06)   → tag v1.0.0
 ├── docs/final-report           → PR #8 (sprint log, report, demo)
 └── feature/grades-csv-export   → GitHub PR #1 (US07, merged + CI green)
```

**Commit discipline**

- One logical change per commit; messages follow
  `type(scope): imperative summary` with a body explaining *why*
  (`feat(students): reject duplicate student numbers and e-mails`).
- `type` ∈ `feat`, `fix`, `test`, `docs`, `chore`, which makes the history
  readable and filterable (`git log --oneline --grep="feat(students)"`).
- Tests are committed with — or immediately after — the feature, never "later".
- 30 feature/documentation commits on top of 9 merge commits: the history of a
  two-week project, not a single dump.

**Technical choices that served the process**

- One Flask **blueprint per backlog item** (`web/students.py`, `web/courses.py`,
  `web/grades.py`, `web/search.py`): each branch adds *its* module, so Pull
  Requests stay small and merge conflicts stay rare.
- `schema.sql` and the application factory were committed **before** the first
  feature branch — the technical enabler identified at Sprint Planning.
- `.gitignore` excludes `instance/`, `*.sqlite` and `__pycache__` from the first
  commit: no database, no secret, no generated file ever enters the history.
- Annotated tags `v0.1.0-sprint1` and `v1.0.0` mark the two accepted increments,
  so a reviewer can inspect exactly what was demonstrated at each Sprint Review.

## 5. GitHub: collaboration, review and controlled integration

GitHub was the **integration gate**. Nothing reached `main` without a Pull
Request, and every Pull Request was read by someone other than its author.

- **Repository** `student-management-system`; the settings the team works with are
  reproduced in `GITHUB_SETUP.md` §4–§5: collaborators added as *Write*, `main`
  protected (no direct push, one approving review).
- **9 Pull Requests**: eight during the two sprints (records #01–#08) plus the
  live one that delivered US07, which GitHub numbered **#1** because it is the
  repository's first PR. Each has a
  description produced from `.github/pull_request_template.md`: what is
  delivered, how to test it, acceptance criteria, Definition of Done checklist.
- **Code review with real consequences** — three examples:
  - PR #2: *"the UNIQUE constraint will raise a 500 if two students share a
    number; validate in the route"* → `feat(students): reject duplicate student
    numbers and e-mails`.
  - PR #4: *"a teacher can grade the same student twice in the same course"* →
    duplicate rule added before merge.
  - PR #5: *"the form action is hard-coded to the create route"* → the action
    became conditional and the edit route was fixed instead of being patched in
    the template.
- **Merge strategy:** `--no-ff` merge commits whose message references the PR
  (`Merge pull request #4 from feature/grade-management`). The network graph
  therefore shows the sprint structure, and `git log --merges` is a readable list
  of accepted increments.
- **Issues/board on GitHub** were not duplicated: ClickUp remained the planning
  tool, GitHub the code tool, and the link between them is the PR URL stored in
  the ClickUp task.

## 6. How the four fit together — the traceability chain

```
User story (docs/02)  ──►  ClickUp task (priority, points, sprint, assignee)
        │                              │
        │                              ├─ moved To Do at Sprint Planning
        ▼                              ▼
estimated in Sprint Planning ──► branch feature/xxx  ──► commits (type(scope): …)
                                                          │
                                                          ▼
                              ClickUp: In Progress ──► git push ──► Pull Request
                                                          │
                                       reviewer comments │ tests must be green
                                                          ▼
                              ClickUp: Testing ──► merge --no-ff ──► main
                                                          │
                                                          ▼
                              ClickUp: Done  ──► Sprint Review ──► tag vX.Y.Z
```

**Worked example — US01 "Register a student"**

1. **Scrum:** the story is written with three acceptance criteria; it is
   estimated at 5 points and ranked first in the backlog.
2. **ClickUp:** task `US01 Add student`, assignee Student C, priority High, due
   13/11, 5 points, Sprint 1. Moved `Backlog → To Do` at planning.
3. **Git:** `feature/student-registration` is created from `main`; three commits
   appear — the feature, the duplicate rule, the tests. The task moves to
   `In Progress` when the branch is pushed.
4. **GitHub:** a Pull Request is opened, the template is filled, Student B
   reviews and requests the uniqueness validation in the route. The author pushes
   the fix. The task moves to `Testing` when the PR is opened.
5. **Scrum:** the PR is merged (`--no-ff`), the tests are green, the Product Owner
   accepts the story at the Sprint Review, the task moves to `Done`, and the
   accepted increment is tagged `v0.1.0-sprint1`.

The same chain was followed for the five other stories, which is why the
repository can be audited story by story.

## 7. Results

| Indicator | Value |
| --------- | ----- |
| User stories delivered | 7 / 7 (the six Sprint 1–2 stories + US07 after `v1.0.0`) |
| Story points | 29 committed (18 + 11) · 34 delivered with US07 |
| Sprints | 2 two-week sprints, goals met |
| Branches | 9 work branches + `main` |
| Commits | 30 feature/documentation + 9 merges (39 total) |
| Pull Requests | 9 merged (8 sprint records + GitHub PR #1) |
| Automated tests | 40, all green (`pytest`, also on GitHub Actions) |
| Releases | `v0.1.0-sprint1`, `v1.0.0` |
| Lines of application code | ≈ 1 400 (Python + Jinja + CSS), plus ≈ 300 lines of tests |

> **GitHub numbering.** The sprint records in `docs/pull-requests/` use the
> project's own numbering (#01 → #09). Pull requests are numbered per
> repository, so the live PR that delivered US07 appears as **#1** on GitHub
> (merged 14/12/2026, CI green). Both refer to the same review workflow.

## 8. Problems encountered and lessons learned

| Problem | Consequence | Correction |
| ------- | ----------- | ---------- |
| Dependency discovered during implementation (grades needed courses) | Two idle days | Write "blocked by" in ClickUp at planning |
| Board moved to `Testing` after the merge | Board under-reported WIP | Move the task when the PR is opened |
| No continuous integration at the start | Reviewer caught two regressions | GitHub Actions added in Sprint 3 (`.github/workflows/ci.yml`), green on every push |
| ClickUp is external to the repository | Board could be lost | CSV export + setup guide committed in `clickup/` |
| Placeholder identities in commits | Author names must be real for the submission | `git config` before the first commit, or rewrite authors (see `GITHUB_SETUP.md`) |

**Main lesson:** the tools do not integrate by themselves; they integrate through
**one identifier and one Definition of Done**. Here the identifier is the story ID
(`US01`…) repeated in the ClickUp task, the branch, the commits and the Pull
Request title, and the Definition of Done is what forces the chain to its end.

## 9. Conclusion

Scrum decided *what* to build and *when* it was finished, ClickUp made that plan
visible to the whole team, Git recorded each step of the construction and GitHub
turned individual work into reviewed, integrated increments. The result is not
only a working Student Management System — seven stories, two sprints, 40 tests,
nine Pull Requests — but a project where **any claim can be verified**:
open a ClickUp task, follow the branch, read the Pull Request, run the tests.

## Appendix — commands used daily

```powershell
git checkout -b feature/student-search      # one branch per backlog item
git add . ; git commit -m "feat(search): …" # small, typed commits
git push -u origin feature/student-search   # publish for review
git checkout main ; git pull                # integrate the reviewed work
git merge --no-ff feature/student-search    # keep the sprint structure
git tag -a v1.0.0 -m "Sprint 2 increment"   # mark the accepted increment
python -m pytest -q                         # Definition of Done check
```

## Appendix B — Deliverables and where to verify them

| # | Deliverable | Status | Evidence |
| - | ----------- | ------ | -------- |
| 1 | ClickUp project | Rebuildable | `clickup/backlog-import.csv` (13 tasks) + `docs/05-clickup-setup.md` |
| 2 | ≥ 6 user stories | 7 delivered | `docs/02-user-stories.md` (US01 → US07, acceptance criteria) |
| 3 | Scrum roles | Assigned | `docs/04-scrum-roles.md` |
| 4 | GitHub repository | Public | <https://github.com/barkarfiras-dot/student-management-system> |
| 5 | ≥ 3 meaningful commits | 39 | 30 typed + 9 merge commits (`git log --oneline`) |
| 6 | ≥ 2 branches | 10 | `main` + 9 work branches (`git branch -a`) |
| 7 | ≥ 1 Pull Request | PR #1 merged | <https://github.com/barkarfiras-dot/student-management-system/pull/1> |
| 8 | Sprint demonstration | Script + screenshots | `docs/08-demonstration.md`, `docs/screenshots/` (9 images) |
| 9 | Integration report | This document | `docs/07-integration-report.md` / `.pdf` |
| 10 | Working application | Flask + SQLite | `python run.py` → <http://127.0.0.1:5000> |

**Verification performed on 14 December 2026**

```text
python -m pytest -q                      40 passed
git rev-list --count HEAD                39  (30 typed + 9 merges)
git ls-remote --heads origin             10
GET /  ·  GET /students                  200
GET /grades/report.csv?student_id=1      200
GET /search?q=ben                        200
```

**ClickUp.** The board is rebuilt exactly from `clickup/backlog-import.csv` and
`docs/05-clickup-setup.md` (space, lists, statuses, fields, 13 tasks).

