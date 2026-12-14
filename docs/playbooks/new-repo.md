# Start a new repo

**When to use:** creating any new repo. · **Last reviewed:** 2026-12-14

> **Draft.** This becomes "create from the template repo, then do the settings" once the template exists.

## Checklist

### Files (the template repo will provide these)

- [ ] Licence, `README.md` (with a "How this was built" note) and `SECURITY.md`.
- [ ] `AGENTS.md` - the shared core copied from the handbook, plus a "This repo" section - and a `CLAUDE.md` that
  imports it, plus the Claude Code guardrails in `.claude/` ([Documentation](../standards/docs.md#agentsmd-in-every-repo)).
- [ ] Pull request template.
- [ ] CI with the [standard checks](../standards/ci-cd.md#standard-checks), Dependabot, and a local `scripts/check.sh`.

### Settings (by hand - a template doesn't copy them)

- [ ] **Merging:** squash only, default message "Pull request title and description"; delete head branches automatically
  ([Git & pull requests](../standards/git-and-prs.md#merging)).
- [ ] **Rulesets on `main`:** "Protect main" (pull request + all standard checks, no force-push or deletion, no bypass) and
  "Require approval" (1 approval, stale approvals dismissed, last pusher can't approve; admins may bypass for pull
  requests only) ([AI-use policy](../principles/ai-use-policy.md#agent-guardrails)).
- [ ] **Security:** secret scanning, push protection, Dependabot alerts and security updates, private vulnerability
  reporting; Actions must be pinned to full-length SHAs ([Security](../standards/security.md)).
- [ ] **Agents:** add `htflynn0-bot` as a collaborator with **Write** access, if agents will work in the repo.

### First change

- [ ] Make the first change on a branch, through a pull request, and check every required check runs.
