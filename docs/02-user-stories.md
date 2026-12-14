# 02 — User Stories

Format: *As a `<role>`, I want `<functionality>`, so that `<benefit>`.*
Every story carries acceptance criteria written as *Given / When / Then* and an
estimate in story points (Fibonacci scale).

## US01 — Register a student · **High** · 5 points · Sprint 1

> As an **administrator**, I want to **add a student** so that **student
> information is recorded**.

**Acceptance criteria**

- Given the registration form, when I submit a valid number, first name, last
  name and e-mail, then the student appears in the student list and a success
  message is displayed.
- Given an existing student number or e-mail, when I submit the form, then the
  record is rejected with an explanatory error and no row is created.
- Given an empty required field, when I submit, then the form is shown again
  with the previous values preserved.

## US02 — Modify student information · **Medium** · 3 points · Sprint 2

> As an **administrator**, I want to **modify student information** so that
> **records remain up to date**.

**Acceptance criteria**

- Given an existing student, when I open the edit page, then the form is
  pre-filled with the current values.
- Given a modified e-mail or number that belongs to another student, when I
  save, then the change is rejected and the original record is untouched.
- Given a successful update, then the student detail page shows the new values
  and a confirmation message.

## US03 — Enter grades · **High** · 8 points · Sprint 1

> As a **teacher**, I want to **add grades** so that **student results can be
> managed**.

**Acceptance criteria**

- Given a student and a course, when I save a score between 0 and 20, then the
  grade is stored and listed on the grades page.
- Given a score below 0 or above 20, when I submit, then the grade is rejected
  with a validation message.
- Given an existing grade for the same student, course and semester, when I
  submit again, then the duplicate is rejected.
- Given any grade, then the list shows the student name, course, score and a
  pass/fail badge.

## US04 — View a student's grade report · **High** · 5 points · Sprint 2

> As a **student**, I want to **view my grades** so that **I can monitor my
> results**.

**Acceptance criteria**

- Given a student number, when I open the grade report, then every grade of that
  student is displayed with the course, credits, score and semester.
- Given several grades, then the report shows the weighted average out of 20 and
  the number of credits earned (score ≥ 10).
- Given a student without grades, then the report displays an explicit empty
  state instead of an error.

## US05 — Manage courses · **Medium** · 5 points · Sprint 1

> As an **administrator**, I want to **manage courses** so that **courses remain
> organised**.

**Acceptance criteria**

- Given the course form, when I submit a unique code, title, credits and
  teacher, then the course appears in the catalogue.
- Given a duplicated course code, when I submit, then the creation is rejected.
- Given a course with no grades, when I delete it, then it disappears from the
  catalogue.
- Given a course that already has grades, when I try to delete it, then the
  deletion is refused to protect the results.

## US06 — Search for a student · **Low** · 3 points · Sprint 2

> As a **user**, I want to **search for a student** so that **I can quickly find
> information**.

**Acceptance criteria**

- Given a search box, when I type a full or partial student number, first name,
  last name or e-mail, then matching students are listed.
- Given a query with no match, then a clear "no result" message is displayed.
- Given an empty query, then the page invites the user to type at least two
  characters instead of listing everybody.

## US07 — Export a grade report to CSV · **Medium** · 5 points · Sprint 3

> As the **secretary**, I want to **export a student's grade report as a CSV
> file** so that **I can prepare transcripts in a spreadsheet**.

**Acceptance criteria**

- Given a student with grades, when I click *Export CSV* on the report, then a
  `text/csv` file is downloaded with one line per grade (code, title, credits,
  semester, score, result).
- Given several grades, then the weighted average and the earned credits are
  repeated at the end of the file.
- Given a student without grades, then the file contains the header only and no
  error is raised.
- Given the download, then the filename contains the student number.

## Traceability

| Story | Priority | Points | Sprint | Git branch | Merged in |
| ----- | -------- | ------ | ------ | ---------- | --------- |
| US01 | High   | 5 | Sprint 1 | `feature/student-registration` | PR #2 |
| US03 | High   | 8 | Sprint 1 | `feature/grade-management`     | PR #4 |
| US05 | Medium | 5 | Sprint 1 | `feature/course-management`    | PR #3 |
| US04 | High   | 5 | Sprint 2 | `feature/view-grades`          | PR #6 |
| US02 | Medium | 3 | Sprint 2 | `feature/edit-student`         | PR #5 |
| US06 | Low    | 3 | Sprint 2 | `feature/student-search`       | PR #7 |
| US07 | Medium | 5 | Sprint 3 | `feature/grades-csv-export`    | GitHub PR #1 |
