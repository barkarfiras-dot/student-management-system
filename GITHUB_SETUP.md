# Publishing the project to GitHub

Everything is ready locally: the application, the eight reviewed Pull Requests
(recorded in `docs/pull-requests/`), the tags and the nine branches. This page
explains how to publish it and how to obtain the live Pull Request required by the
assignment.

---

## 1. Use your real identity in the commits (2 min)

The history currently uses the team placeholders `Student A/B/C`. Replace them
with the real members before publishing, otherwise the teacher cannot attribute
the commits.

```powershell
git config --global user.name  "Your Real Name"
git config --global user.email "your.real@email.com"
git config --global init.defaultBranch main
```

Two options for the existing history:

**Option A — keep the placeholder authors (simplest).** The commit dates, the
structure and the review records stay intact; mention the mapping in the README:

| Placeholder | Real member | Role |
| ----------- | ----------- | ---- |
| Student A | … | Product Owner |
| Student B | … | Scrum Master |
| Student C | … | Developer |

**Option B — rewrite the authors** so each commit carries a real identity
(requires `git-filter-repo`):

```powershell
pip install git-filter-repo
# one mailmap line per placeholder, then:
git filter-repo --mailmap .mailmap
```

## 2. Create the empty repository (2 min)

1. <https://github.com/new>
2. Name: **student-management-system** · Visibility: Public (or Private + invite
   the teacher) · **do not** add a README, `.gitignore` or licence.
3. Copy the URL, for example `https://github.com/barkarfiras-dot/student-management-system.git`.

## 3. Push the whole history (2 min)

```powershell
cd C:\Users\tassili\Documents\EX8
git remote add origin https://github.com/barkarfiras-dot/student-management-system.git
git push -u origin main
git push --all origin          # the nine work branches
git push --tags origin         # v0.1.0-sprint1 and v1.0.0
```

Check on GitHub:

- **Code → branches**: `main` + 9 branches (`docs/…`, `feature/…`).
- **Code → commits**: 31 commits, typed messages.
- **Code → tags / releases**: the two sprint increments.
- **Insights → Network**: the `--no-ff` merges of each story.

## 4. Invite the collaborators (2 min)

**Settings → Collaborators and teams → Add people** → GitHub usernames or the
university e-mail addresses of the other two members (role **Write**).

## 5. Branch protection on `main` (optional, 2 min)

**Settings → Branches → Add branch protection rule** → pattern `main`:

- [x] Require a pull request before merging
- [x] Require approvals: **1**
- [x] Dismiss stale approvals when new commits are pushed
- [x] Require status checks to pass — select the `pytest` job of the **CI**
  workflow (it exists since Sprint 3, see `.github/workflows/ci.yml`)

This makes the rule "nobody pushes to `main`" enforceable instead of a promise.

## 6. Pull Requests on GitHub

### Why the eight sprint PRs cannot be reopened

The eight Pull Requests of the two sprints were **merged locally** with GitHub's
`--no-ff` convention (`Merge pull request #4 from feature/grade-management`).
Their history, description and review threads are preserved in
`docs/pull-requests/`. GitHub cannot display a PR for a branch whose commits are
already in `main` — it would answer *"There isn't anything to compare"*.

That is why the US07 branch was deliberately left unmerged and pushed as a live
Pull Request.

### ✅ Done — the live Pull Request is merged

**GitHub pull request #1** (base `main` ← `feature/grades-csv-export`,
`feat(grades): export a grade report to CSV (US07)`) was created and merged on
**14/12/2026**, merge commit `0199d02`. The CI workflow ran on the branch and on
`main`: both green, 40 tests.

> Pull requests are numbered per repository, so the live PR is **#1** on GitHub
> while the sprint records use the project's own numbering (#01 → #08).

The procedure below stays valid for any future Pull Request (Sprint 3, US07
follow-ups, CI improvements).

### Procedure for a new Pull Request

1. Push the branch: `git push -u origin feature/xxx`.
2. Open `https://github.com/barkarfiras-dot/student-management-system` →
   **Compare & pull request** (the banner appears after the push).
3. Title in the `type(scope): summary` format; body from
   `.github/pull_request_template.md` or the matching record in
   `docs/pull-requests/`.
4. **Create pull request** → **Files changed** → leave a review comment →
   **Review changes** → *Request changes* or *Approve*.
5. **Merge pull request** (merge commit, not squash, to keep the sprint graph),
   then bring the merge back locally:

```powershell
git checkout main
git pull
python -m pytest -q        # 40 tests
```

> If your teacher wants **several** visible PRs, repeat the operation with a
> second small branch created from `main`, for example
> `git checkout -b feature/escape-like-wildcards` (the improvement recorded in
> Sprint 2 retrospective) — open, review and merge it on GitHub.

## 7. Repository presentation

On the repository home page, **About** (gear icon):

- **Description:** `Student Management System — Agile practical work (Scrum + ClickUp + Git + GitHub)`
- **Topics:** `flask`, `sqlite`, `scrum`, `clickup`, `agile`, `education`
- **Website:** leave empty

## 8. Deliverables checklist

| # | Deliverable | Where to find it |
| - | ----------- | ---------------- |
| 1 | ClickUp project (backlog + sprints) | ClickUp workspace `Student Management System`; rebuild with `clickup/backlog-import.csv` and `docs/05-clickup-setup.md` |
| 2 | ≥ 6 user stories | `docs/02-user-stories.md` (6 sprint stories + US07) |
| 3 | Scrum roles | `docs/04-scrum-roles.md` |
| 4 | GitHub repository link | this page, section 2 → paste the URL in the submission and in the README |
| 5 | ≥ 3 meaningful commits | 30 typed commits + 9 merge commits (`git log --oneline`) |
| 6 | ≥ 2 branches | 10 branches: `main` + 9 work branches (see section 3) |
| 7 | ≥ 1 Pull Request | GitHub PR #1 merged (CI green) + 8 sprint records in `docs/pull-requests/` |
| 8 | Sprint demonstration | `docs/08-demonstration.md` + `docs/screenshots/` |
| 9 | Integration report | `docs/07-integration-report.md` |
| 10 | Software application | `python run.py` → <http://127.0.0.1:5000> |

The repository URL is already written in `README.md` (line 9):

```markdown
**GitHub repository:** https://github.com/barkarfiras-dot/student-management-system
```
