# Recover from a bad change

**When to use:** something merged to `main` broke the site, a deploy or a check. · **Last reviewed:** 2026-12-14

## Checklist

- [ ] **Stop the damage first, investigate second.** On the merged pull request, click **Revert** - GitHub opens a
  pull request that undoes it. Because merges are squashed, one pull request is one commit to revert.
- [ ] Let the revert's checks pass, approve it and merge it. Never push a fix straight to `main` - the rulesets won't
  allow it anyway.
- [ ] **Check the deploy:** the Pages deploy runs on every merge to `main`; confirm it succeeded and the site is back.
- [ ] **Fix forward** on a new branch, with a test or check that would have caught the problem.
- [ ] **Write it up** in the [learning log](../learning-log/index.md): what broke, why the checks missed it, and what
  changed.
