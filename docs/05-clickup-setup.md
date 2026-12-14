# 05 — ClickUp Workspace Setup

The ClickUp project is the visible control panel of the sprint: every user story is
a task, every task moves through the same five statuses, and every task links to
the Git branch and Pull Request that delivered it.

- **Workspace:** `Student Management System`
- **Space:** `Agile Delivery`
- **Folder:** `Sprint 1 — 09/11 → 22/11/2026` and `Sprint 2 — 23/11 → 06/12/2026`
- **Lists:** `Product Backlog`, `Sprint 1`, `Sprint 2` (US07, delivered after
  `v1.0.0`, stays in `Product Backlog` and is linked to GitHub PR #1)

## 1. Create the workspace and the space

1. ClickUp → **Workspace avatar → Workspace settings → Members** → invite
   `student.a@univ-biskra.dz`, `student.b@univ-biskra.dz`,
   `student.c@univ-biskra.dz` (role **Member**).
2. Left sidebar → **Create Space** → name `Agile Delivery`, colour blue.
3. Inside the space → **Create Folder** → `Sprint 1 — 09/11 → 22/11/2026`.
4. Inside the folder → **Create List** → `Sprint 1`.
5. Repeat for `Sprint 2`, and create one more top-level list named
   `Product Backlog`.

## 2. Create the five statuses

In each list: **List settings (…) → Statuses → Customise** and keep exactly:

| Order | Status | Colour | Meaning |
| ----- | ------ | ------ | ------- |
| 1 | `Backlog`     | grey   | Not committed to a sprint |
| 2 | `To Do`       | blue   | Committed at Sprint Planning, not started |
| 3 | `In Progress` | purple | Branch created, code being written |
| 4 | `Testing`     | orange | Pull Request open, tests and review running |
| 5 | `Done`        | green  | PR merged, acceptance criteria met |

The same five statuses must exist in `Product Backlog` and in both sprint lists,
so a task can be moved without losing its state.

## 3. Create the custom fields on `Product Backlog`

| Field | Type | Used for |
| ----- | ---- | -------- |
| `Story Points`      | Number | Estimate (Fibonacci) |
| `Sprint`            | Dropdown (`Sprint 1`, `Sprint 2`, `Sprint 3`) | Sprint allocation |
| `Acceptance Criteria` | Text (long) | Testable conditions |
| `Git Branch`        | Text | Branch that implements the item |
| `Pull Request`      | URL | Link to the GitHub PR |

Then **List settings → Import → CSV** and select
[`clickup/backlog-import.csv`](../clickup/backlog-import.csv), mapping each CSV
column to the field of the same name. The file already contains the seven backlog
items and the six sprint ceremonies, with statuses, priorities, assignees, due
dates and story points.

## 4. Views to configure

| View | Configuration | What it proves |
| ---- | ------------- | -------------- |
| **Board** (group by Status) | List `Sprint 1` | The sprint workflow: Backlog → Done |
| **List** (group by Sprint) | List `Product Backlog` | The ordered backlog with points |
| **Table** | Columns: Priority, Story Points, Assignee, Due date, Git Branch, Pull Request | Traceability task ↔ Git |
| **Calendar** | By due date | Sprint timeline |
| **Dashboard** | Cards: tasks per status, points per sprint, points per assignee | Sprint progress for the review |

## 5. Keep the board alive during the sprint

1. **Sprint Planning** — move the selected items from `Backlog` to `To Do`, set the
   due date and the assignee.
2. **When the branch is created** — move the task to `In Progress` and paste the
   branch name in `Git Branch`.
3. **When the Pull Request is opened** — move the task to `Testing` and paste the PR
   URL in `Pull Request`. The reviewer leaves comments in GitHub and the answers are
   summarised in the ClickUp task.
4. **When the PR is merged** — move the task to `Done` and add a comment with the
   merge commit hash.
5. **Daily Scrum** — the board is the only artefact discussed: what moved, what is
   blocked.

## 6. Screenshots to capture for the submission

1. Workspace with the three lists and the folder structure.
2. `Product Backlog` in Table view, showing points and sprint column.
3. `Sprint 1` board with all tasks in `Done`.
4. A task detail: description, assignee, priority, due date, points, and the
   `Git Branch` / `Pull Request` fields filled in.
5. The dashboard with points per sprint.

## 7. Alternative: create everything through the API

If you prefer not to click, the same structure can be created with the ClickUp API
(`POST /api/v2/space/{space_id}/list`, then `POST /api/v2/list/{list_id}/task`).
The CSV import is faster and does not require a personal API token.
