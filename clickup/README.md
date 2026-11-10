# ClickUp import file

`backlog-import.csv` contains the complete ClickUp content of the project:

- the **six Product Backlog items** (US01 → US06) with priority, story points,
  sprint, assignee, due date and acceptance criteria;
- the **six sprint ceremonies** (planning, review, retrospective for both sprints).

## How to import

1. Create the workspace `Student Management System`, the space `Agile Delivery`
   and the list `Product Backlog` (see `docs/05-clickup-setup.md`).
2. Create the statuses `Backlog → To Do → In Progress → Testing → Done` and the
   custom fields `Story Points`, `Sprint`, `Acceptance Criteria`, `Git Branch`,
   `Pull Request`.
3. In the list: **… → Import → CSV**, upload this file, then map:

   | CSV column | ClickUp target |
   | ---------- | -------------- |
   | `Task Name` | Task name |
   | `Description` | Description |
   | `Status` | Status |
   | `Priority` | Priority |
   | `Assignee` | Assignee (invite these e-mail addresses first) |
   | `Due Date` | Due date (`YYYY-MM-DD`) |
   | `Story Points` | Custom field `Story Points` (number) |
   | `Sprint` | Custom field `Sprint` (dropdown) |
   | `Acceptance Criteria` | Custom field `Acceptance Criteria` (text) |

4. After import, open each task and fill `Git Branch` and `Pull Request` from the
   traceability table in `docs/02-user-stories.md`.

> The CSV records the **final** state of the sprint (all tasks `Done`). To replay
> the sprint live in front of the teacher, set the sprint tasks back to `Backlog`
> before the demonstration, then move them across the board as you show each
> feature.
