# Cut a release

**When to use:** publishing a version of something other people depend on. · **Last reviewed:** 2026-12-14

> **Draft.** The handbook itself doesn't cut releases yet - it uses a dated [changelog](https://github.com/htflynn0/engineering-handbook/blob/main/CHANGELOG.md)
> and the shared-core version instead. This playbook is for repos that ship software.

## Checklist

- [ ] All required checks on `main` are green.
- [ ] Decide the version number from the changes since the last release (Conventional Commit types make this mechanical:
  `feat` → minor, `fix` → patch, breaking change → major).
- [ ] Update the changelog in a pull request, and merge it.
- [ ] **Owner only:** tag the merge commit and publish the release notes. Agents never create tags or releases
  ([AI-use policy](../principles/ai-use-policy.md#what-agents-may-and-may-not-do)).
- [ ] Verify the published artefact or deployment.

## Open questions

- Versioning scheme (SemVer?) and whether releases are automated from Conventional Commits (e.g. release-please).
- A tag ruleset so release tags can't be moved or deleted.
