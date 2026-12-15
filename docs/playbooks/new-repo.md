# Start a new repo

**When to use:** creating any new repo. · **Last reviewed:** 2026-12-15

A new repo starts from [python-project-template](https://github.com/htflynn0/python-project-template), which provides
the files and the rulesets to import. GitHub doesn't copy settings from a template, so the rest are set by hand, in the
order below: about five minutes per repo. Steps marked **Owner** are done by htflynn0 in the browser; the agent account
can't do them.

## 0. Once per account (Owner)

Your avatar → **Settings → Code security**. Tick **Automatically enable for new (public) repositories** for:

- [ ] Private vulnerability reporting
- [ ] Dependency graph
- [ ] Dependabot alerts
- [ ] Dependabot security updates

Use the checkboxes, not **Enable all**: that changes every existing repo. Malware alerts, secret scanning and push
protection have no account-wide switch, so they stay per repo (step 2).

## 1. Create the repo (Owner)

- [ ] Open <https://github.com/new?template_owner=htflynn0&template_name=python-project-template>, name the repo
  (lowercase), choose the visibility and click **Create repository**.
- [ ] **Settings → Collaborators:** add `htflynn0-bot` with **Write** access, if agents will work in the repo. Accept
  the invite while signed in to GitHub as `htflynn0-bot`.

Not a Python repo? Start from the template anyway: keep `AGENTS.md`, `CLAUDE.md`, `.claude/`, the licence, `SECURITY.md`,
the pull request template, `.github/rulesets/`, `pr-title.yml`, `links-weekly.yml` and the non-Python jobs in `ci.yml`;
replace the rest with the repo's own build and tests ([standard checks](../standards/ci-cd.md#standard-checks)), and
edit the required checks in "Protect main" after importing it.

## 2. Settings (Owner)

Do these straight after creating the repo - the rulesets don't need the checks to have run first.

### Rulesets on `main`

The two rulesets are in the new repo's `.github/rulesets/` ([AI-use policy](../principles/ai-use-policy.md#agent-guardrails)).
Download each file (**Download raw file** on its GitHub page), then:

- [ ] **Settings → Rulesets → New ruleset → Import a ruleset** → `protect-main.json` → **Create** at the very bottom.
- [ ] The same for `require-approval.json`. Check its bypass list shows **Repository admin**, **For pull requests only**.

Nothing is saved until you click **Create** at the bottom of the page.

### Merging

**Settings → General → Pull Requests** ([Git & pull requests](../standards/git-and-prs.md#merging)):

- [ ] Allow **squash merging** only, with the default message **Pull request title and description**.
- [ ] Tick **Automatically delete head branches**.

### Security

**Settings → Advanced Security** ([Security](../standards/security.md)). Step 0 turned most of these on already; add:

- [ ] **Malware alerts**, and **Secret Protection** with **push protection**: on.
- [ ] Check that private vulnerability reporting, Dependabot alerts and Dependabot security updates show as on.

### Actions

**Settings → Actions → General** - each section has its own **Save**:

- [ ] **Actions permissions:** tick **Require actions to be pinned to a full-length commit SHA**.
- [ ] **Workflow permissions:** **Read repository contents and packages permissions**, and leave **Allow GitHub
  Actions to create and approve pull requests** unticked.

## 3. Verify (agent)

The agent runs, from a clone of the new repo:

```bash
scripts/verify-settings.sh
```

It checks the merge settings, that both rulesets exist, are active, apply to `main` and match the files in
`.github/rulesets/`, and that private vulnerability reporting is on. It exits non-zero on any failure. Security,
Dependabot, Actions and bypass settings aren't readable with Write access: the script lists them, and htflynn0
confirms them on screen.

## 4. Make it yours (agent, first pull request)

- [ ] Rename the example package: `src/python_project_template/`, `name` in `pyproject.toml` and `source` under
  `[tool.coverage.run]`. Replace its code and tests.
- [ ] Rewrite `README.md` (keep a "How this was built" note) and the "This repo" section of `AGENTS.md`
  ([Documentation](../standards/docs.md#agentsmd-in-every-repo)).
- [ ] Update `SECURITY.md`: its advisory link still points at the template, and its scope describes the template.
- [ ] Open it as a pull request; every required check must run and pass.

## 5. Merge the first pull request (Owner)

- [ ] Approve and squash-merge the first pull request. From here on, every change goes through a pull request.
