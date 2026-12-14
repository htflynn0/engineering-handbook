# Start a new repo

**When to use:** creating any new repo. · **Last reviewed:** 2026-12-14

A new repo starts from [python-project-template](https://github.com/htflynn0/python-project-template), which provides
the files. GitHub doesn't copy settings from a template, so those are set by hand, in the order below. Steps marked
**Owner** are done by htflynn0 in the browser; the agent account can't do them.

## 1. Create the repo (Owner)

- [ ] On python-project-template, click **Use this template** → **Create a new repository**. Pick the visibility.
- [ ] **Settings → Collaborators:** add `htflynn0-bot` with **Write** access, if agents will work in the repo. Accept
  the invite while signed in to GitHub as `htflynn0-bot`.

Not a Python repo? Start from the template anyway: keep `AGENTS.md`, `CLAUDE.md`, `.claude/`, the licence, `SECURITY.md`,
the pull request template, `pr-title.yml`, `links-weekly.yml` and the non-Python jobs in `ci.yml`; replace the rest with
the repo's own build and tests ([standard checks](../standards/ci-cd.md#standard-checks)).

## 2. Make it yours (agent, first pull request)

- [ ] Rename the example package: `src/python_project_template/`, `name` in `pyproject.toml` and `source` under
  `[tool.coverage.run]`. Replace its code and tests.
- [ ] Rewrite `README.md` (keep a "How this was built" note) and the "This repo" section of `AGENTS.md`
  ([Documentation](../standards/docs.md#agentsmd-in-every-repo)).
- [ ] Open it as a pull request, and check that every CI check runs and passes. Required checks can only be added to a
  ruleset once they've run in the repo.

## 3. Settings (Owner)

### Merging

**Settings → General → Pull Requests** ([Git & pull requests](../standards/git-and-prs.md#merging)):

- [ ] Allow **squash merging** only, with the default message **Pull request title and description**.
- [ ] Tick **Automatically delete head branches**.

### Rulesets on `main`

**Settings → Rulesets → New ruleset → New branch ruleset**, twice
([AI-use policy](../principles/ai-use-policy.md#agent-guardrails)). For both: enforcement **Active**, and under
**Target branches** → **Add target** → **Include default branch**. A ruleset without a target applies to nothing,
and still shows as Active.

- [ ] **Protect main** - empty bypass list.
  - **Restrict deletions** and **Block force pushes**.
  - **Require a pull request before merging:** 0 approvals, dismiss stale approvals, require conversation resolution.
  - **Require status checks to pass:** require branches to be up to date, and add every check from the first pull
    request by name, with source **GitHub Actions**.
- [ ] **Require approval** - bypass list: **Repository admin**, set to **For pull requests only**.
  - **Require a pull request before merging:** 1 approval, dismiss stale approvals, require approval of the most
    recent reviewable push, require conversation resolution.

Click **Create** (or **Save changes**) at the very bottom of the page - nothing is saved until you do.

### Security and Actions

**Settings → Advanced Security** ([Security](../standards/security.md)):

- [ ] Private vulnerability reporting, Dependabot alerts, malware alerts, Dependabot security updates, and secret
  scanning with push protection: all on.

**Settings → Actions → General** - each section has its own **Save**:

- [ ] **Actions permissions:** tick **Require actions to be pinned to a full-length commit SHA**.
- [ ] **Workflow permissions:** **Read repository contents and packages permissions**, and leave **Allow GitHub
  Actions to create and approve pull requests** unticked.

## 4. Verify (agent)

The agent account can read some settings back; ask it to check, replacing `OWNER/REPO`:

```bash
gh api repos/OWNER/REPO --jq '{allow_squash_merge, allow_merge_commit, allow_rebase_merge, delete_branch_on_merge}'
gh api repos/OWNER/REPO/rules/branches/main    # both rulesets must appear here - one missing has no target
gh api repos/OWNER/REPO/private-vulnerability-reporting
```

The security, Dependabot and Actions settings aren't readable with Write access: confirm them on screen.

## 5. Merge the first pull request (Owner)

- [ ] Approve and squash-merge the first pull request. From here on, every change goes through a pull request.
