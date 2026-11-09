# 04 — Scrum Roles and Responsibilities

The team has three members. A Scrum team of this size is normal for an academic
project, so the two accountabilities are combined with development work — this is
made explicit below so that nobody is both author and sole reviewer of the same
change.

| Role | Team member | Also develops |
| ---- | ----------- | ------------- |
| **Product Owner** | Student A — `student.a@univ-biskra.dz` | US03, US04 |
| **Scrum Master**  | Student B — `student.b@univ-biskra.dz` | US05, US06 |
| **Developer**     | Student C — `student.c@univ-biskra.dz` | US01, US02 |

> The names are placeholders for the practical work; replace them with the real
> team members in the ClickUp workspace and in the Git configuration.

## Product Owner — Student A

**Responsibility:** maximise the value delivered by the team and own the Product
Backlog.

- Writes and orders the user stories, decides priorities.
- Accepts or rejects the result at the Sprint Review, based on the acceptance
  criteria.
- Is the only person who changes the order of the backlog; the team may challenge
  an estimate but not the priority.
- Does **not** assign work or estimate alone — the team estimates together.

**During this project:** prioritised US01/US03 as *High* because no other feature
can be demonstrated without students and grades, and accepted all six stories at
the Sprint Reviews.

## Scrum Master — Student B

**Responsibility:** help the team apply Scrum correctly and remove impediments.

- Facilitates Sprint Planning, the Daily Scrum, the Sprint Review and the
  Retrospective; keeps the timeboxes.
- Protects the sprint scope from unplanned work.
- Tracks the ClickUp board and makes blockers visible.
- Coaches the team on the Definition of Done and on small, reviewable commits.

**During this project:** set up the ClickUp workspace and the Git repository,
maintained the board, and removed the main impediment of Sprint 1 (no shared
database: solved by committing `schema.sql` first).

## Developer — Student C

**Responsibility:** turn backlog items into a working, tested increment.

- Owns the technical design (Flask blueprints, SQLite schema, templates).
- Creates a feature branch per backlog item, commits in small logical steps, and
  opens a Pull Request.
- Reviews the Pull Requests of the other members and runs the test suite before
  merging.

**During this project:** implemented student registration, the shared application
skeleton, and student modification.

## Who does what, per ceremony

| Ceremony | Facilitator | Participants | Output |
| -------- | ----------- | ------------ | ------ |
| Backlog refinement | Product Owner | Whole team | Ordered, estimated stories |
| Sprint Planning | Scrum Master | Whole team | Sprint goal, sprint backlog |
| Daily Scrum (15 min) | Scrum Master | Whole team | Updated ClickUp board, blockers |
| Sprint Review | Scrum Master | Team + Product Owner | Accepted / rejected increment |
| Retrospective | Scrum Master | Whole team | 1–2 concrete improvements |

## Collaboration rules agreed by the team

1. Nobody pushes directly to `main`; every change arrives through a Pull Request
   reviewed by another member.
2. A Pull Request is merged only when `python -m pytest -q` is green.
3. One Pull Request = one backlog item, so the ClickUp task and the Git history
   can be matched one-to-one.
4. Every task carries the branch name and the Pull Request number in ClickUp, so
   the board is the single entry point to the work.
