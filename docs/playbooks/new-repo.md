# Start a new repo

_TODO: replace most of this with "create from the template repo" once it exists._

## Checklist

- [ ] Create the repo with a licence and README.
- [ ] Add `AGENTS.md` (copy the shared core from the handbook, then write the "This repo" section), a `CLAUDE.md` that imports it, and the Claude Code guardrail settings.
- [ ] Add the pull request template (`.github/pull_request_template.md`).
- [ ] Add CI: lint, test, build - actions pinned to commit SHAs.
- [ ] Add Dependabot for GitHub Actions (and the language ecosystem).
- [ ] Add a branch ruleset on `main` ("Protect main"): require a pull request and passing checks; block force-push and deletion; no bypass.
- [ ] Add a second ruleset ("Require approval"): 1 approval, dismiss stale approvals, last pusher can't approve; repository admins may bypass for pull requests only.
- [ ] If agents will work in the repo, add `htflynn0-bot` as a collaborator with **Write** access.
- [ ] Turn on secret scanning, push protection and Dependabot alerts.
- [ ] Turn on "automatically delete head branches".
- [ ] Make the first change on a branch, through a pull request.
