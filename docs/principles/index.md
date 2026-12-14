# Principles

The values behind every standard and playbook in this handbook. When a standard doesn't cover a situation, these
decide it.

## Core principles

### Small, reviewable changes

**Why:** a change I can read in one sitting is a change I can actually review - and undo.
**In practice:** one logical change per pull request, squash-merged with a Conventional Commit title
([Git & pull requests](../standards/git-and-prs.md)).

### Automate the checks, not the judgement

**Why:** machines are reliable at rules and bad at trade-offs; people are the opposite.
**In practice:** every rule that can be checked is a required CI check ([CI/CD](../standards/ci-cd.md)); decisions
that need judgement go to review and, if significant, an [ADR](../architecture/adr/index.md).

### Write it down

**Why:** a decision nobody can find gets made again, differently.
**In practice:** decisions become [ADRs](../architecture/adr/index.md), procedures become
[playbooks](../playbooks/index.md), and lessons go in the [learning log](../learning-log/index.md).

### Secure by default

**Why:** the cheapest security is the kind you don't have to remember.
**In practice:** least-privilege tokens and accounts, pinned actions and tools, no secrets in code, and push protection
on ([Security](../standards/security.md)).

### Enforce it, then say exactly what's enforced

**Why:** a control that's only described is a hope, and a control that's overstated is worse than none - people
stop checking.
**In practice:** limits are enforced by GitHub where possible, local checks are labelled best effort, and known gaps
are written down ([AI-use policy](ai-use-policy.md#known-gaps)).

## Policies

- [AI-use policy](ai-use-policy.md)
