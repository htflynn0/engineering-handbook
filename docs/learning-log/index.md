# Learning log

Short, dated notes on things I've learned. Newest first.

## 2026-12-14 - A guardrail you haven't tried to break isn't a guardrail

I had a panel of AI reviewers on different models review this handbook. The security reviewer bypassed my Git
guard hook in minutes: it only checked the first word of each command, so `bash -c "git push -f"`,
`(git push -f)` or `echo hi & git push -f` sailed through, and so did `gh api -X PUT .../merge`. Several reviewers
also spotted that my docs promised "nothing merges without my approval" while the ruleset requires zero approvals.

What I changed: the hook now parses the whole command (including nested shells), fails closed when unsure, and
has table-driven tests in CI. The docs now say plainly which layer is a hard limit (GitHub's ruleset) and which
is best effort (the local hook).

Lessons: test security controls against bypass attempts, not just the happy path; and describe controls by
what actually enforces them, not what you intended.

Follow-up the same day: a token on my own account couldn't stop an agent merging, because the merge API needs
only the same permissions as opening a pull request. So agents now work as a separate machine account with Write
access, a ruleset requires my approval for its pull requests, and my admin login no longer lives where agents run.

## 2026-12-14 - Docs-as-code handbook

Set up this handbook with MkDocs Material, GitHub Pages and a strict CI build.
Built with Claude Code under enforced guardrails: no pushes to `main`, and every change goes through a pull request I review.
