# 08 — Demonstration of the completed Sprint

**Duration:** 8 minutes · **Presenter:** Student B (Scrum Master), with Student A
for the Product Owner decisions · **Audience:** teacher (playing the customer)

The demonstration follows the sprint: it starts on the ClickUp board (the plan),
then shows the increment in the browser (the product), then the GitHub history
(the proof). Screenshots are stored in `docs/screenshots/`.

---

## Before the demonstration (5 min, off camera)

```powershell
python -m pip install -r requirements.txt
python seed_demo.py        # 4 students, 3 courses, 5 grades
python run.py              # http://127.0.0.1:5000
```

Open in advance:

1. the browser on `http://127.0.0.1:5000`
2. the ClickUp list `Sprint 1` in **Board** view
3. the GitHub repository page → **Insights → Network** and the Pull Requests tab

> If the ClickUp workspace cannot be opened (no Internet), the committed
> `clickup/backlog-import.csv` and `docs/05-clickup-setup.md` are used instead.

---

## Script

### 0:00 — Context (30 s)

> "Two-week sprint, three people, six stories for a Student Management System.
> The sprint goal was: a secretary can register a student, a teacher can record a
> grade, and every result can be consulted, corrected and found. The board is in
> ClickUp, the code is on GitHub, and I will show you each story on both."

**Show:** `docs/screenshots/01-dashboard.png` (or the live dashboard).

### 0:30 — The plan: ClickUp (60 s)

> "Six backlog items, 29 points, two sprints. Each task carries its priority, its
> points and its acceptance criteria. The workflow is Backlog → To Do → In
> Progress → Testing → Done, and a task only reaches Done when its Pull Request is
> merged."

**Show:** ClickUp board of `Sprint 1`, then one task detail (assignee, points,
`Git Branch` and `Pull Request` fields).

### 1:30 — US01 Register a student (60 s)

1. **Students → Register a student**, fill in
   `2026005 / Lina / Cherif / lina.cherif@univ-biskra.dz`, Year 2 → success message
   and the student in the list.
2. Submit the **same number again** → red message *"Student number 2026005 is
   already used."*
3. Open the new student's file.

> "The duplicate rule is exactly what the reviewer asked for in PR #2: the
> database has a UNIQUE constraint, but the user gets a sentence, not an error
> page."

**Show:** `03-register-form.png`, `02-students-list.png`, `04-student-detail.png`.

### 2:30 — US05 Manage courses (45 s)

1. **Courses**: the catalogue with codes, teachers, credits and the number of
   grades per course.
2. Add `GL303 / DevOps / 4 credits / Dr. K. Larbi`.
3. Try to delete `GL301`, which already has grades → refused with a clear message.
4. Delete the course just created with no grade → deleted.

**Show:** `05-courses.png`.

### 3:15 — US03 Enter grades (60 s)

1. **Grades → Enter a grade**: Amina Benali, `GL303`, score `16,5` (French
   comma), semester S1 → *Grade recorded*, displayed as **16.50 / 20 — Pass**.
2. Enter `25` → *"The score must be between 0 and 20."*
3. Enter the same student/course/semester again → *"A grade already exists…"*
4. Filter the list by `GL301`.

**Show:** `06-grade-entry.png`, `07-grades-list.png`.

### 4:15 — US04 View a student's grade report (60 s)

1. Open the student file → **Grade report**.
2. The report lists every course; the cards show **weighted average 15.11 / 20**,
   2 grades, **9 of 9 credits earned**.
3. Select a student without grades → explicit empty state.
4. Click **Download CSV** → the report opens in Excel/Notepad, one line per grade
   plus the average and the credits.

> "US07 came out of the Sprint 2 Review — the Product Owner wanted transcripts in
> Excel. It is the branch behind GitHub PR #1, merged with CI green."

> "The average is weighted by credits, not the arithmetic mean — the reviewer
> insisted, correctly."

**Show:** `08-grade-report.png`.

### 5:15 — US02 Modify a student (45 s)

1. Student file → **Modify** → change the e-mail → saved, the detail page shows
   the new value.
2. Set the student number to another student's number → rejected, record intact.

**Show:** `04-student-detail.png` (after the update).

### 6:00 — US06 Search (30 s)

1. **Search** `benal` → one result.
2. Search `2026` → all 2026 students.
3. Search `zzz` → *"No student matches"*.
4. Type one character → *"Type at least 2 characters"*.

**Show:** `09-search.png`.

### 6:30 — GitHub: the proof (75 s)

> "Same story, on the code side."

1. **Branches**: nine work branches, one per story, all merged into `main`.
2. **Commits**: `feat(students): …`, `test(grades): …`, `docs(clickup): …` —
   typed, scoped, and each one explains why.
3. **Pull Requests**: nine merged PRs — the eight sprint records plus the live
   one (GitHub PR #1, CSV export). Read the review thread of PR #02 in
   `docs/pull-requests/`, then open PR #1 on GitHub to see the merge commit and
   the green CI run.
4. **Tags**: `v0.1.0-sprint1` and `v1.0.0` mark the two accepted increments.
5. `git log --graph --oneline` on the terminal for the sprint structure.

**Show:** GitHub browser tabs, then the terminal.

### 7:45 — Close (15 s)

> "Thirty-eight commits, nine Pull Requests, forty passing tests, seven stories
> delivered. The Sprint goal is met, and everything I claimed in this
> demonstration can be checked in the repository."

---

## Questions the jury may ask — short answers

| Question | Answer |
| -------- | ------ |
| Why ClickUp *and* GitHub? | ClickUp plans and communicates (non-developers read it); GitHub owns the code and the review. The PR link inside the task connects them. |
| What stops someone pushing to `main`? | The protected branch + the team rule written in `docs/04-scrum-roles.md`. |
| Why `--no-ff` merges? | The history keeps one merge commit per story, so the Sprint Review can be audited branch by branch. |
| How do you know a story is really finished? | Definition of Done: merged PR + green tests + acceptance criteria demonstrated + ClickUp task in `Done`. |
| What would you do differently? | Real team identities in the commits from the first day, branch protection set up before the first PR, and the "blocked by" field written at planning. |
