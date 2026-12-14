# Pull Request records

Eight Pull Requests were opened, reviewed and merged during the two sprints;
the ninth (US07, CSV export) was delivered as the live GitHub pull request **#1**
and merged on 14/12/2026 with CI green. Each record below reproduces the
description, the review comments and the resolution, so the review history
survives even if the GitHub repository is not reachable (for example during an
offline defence).

| PR | Branch | Backlog item | Author | Reviewer | Merged |
| -- | ------ | ------------ | ------ | -------- | ------ |
| [#01](PR-01-scrum-planning.md) | `docs/scrum-planning` | — (artefacts) | Student B | Student C | 10/11/2026 |
| [#02](PR-02-student-registration.md) | `feature/student-registration` | US01 | Student C | Student B | 13/11/2026 |
| [#03](PR-03-course-management.md) | `feature/course-management` | US05 | Student B | Student C | 16/11/2026 |
| [#04](PR-04-grade-management.md) | `feature/grade-management` | US03 | Student A | Student B | 21/11/2026 |
| [#05](PR-05-edit-student.md) | `feature/edit-student` | US02 | Student C | Student A | 27/11/2026 |
| [#06](PR-06-view-grades.md) | `feature/view-grades` | US04 | Student A | Student C | 02/12/2026 |
| [#07](PR-07-student-search.md) | `feature/student-search` | US06 | Student B | Student A | 05/12/2026 |
| [#08](PR-08-final-report.md) | `docs/final-report` | — (report) | Student B | Student A | 07/12/2026 |
| [#09](PR-09-grades-csv-export.md) | `feature/grades-csv-export` | US07 | Student C | — | 14/12/2026 (GitHub #1) |

> **Numbering.** These records use the project's own numbering (#01 → #09). On
> GitHub, pull requests are numbered per repository, so the live PR that
> delivered US07 is **pull request #1**; it was created and merged on
> 14/12/2026 with the CI workflow green (40 tests).

Merge commits on `main` follow the GitHub convention:

```
Merge pull request #4 from feature/grade-management

feat(grades): US03 enter grades (8 points)
```

`git log --merges --oneline` therefore lists the accepted increments, and
`git log --graph` shows exactly which sprint each branch belongs to.
