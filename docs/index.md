# Engineering Handbook

How I build software: the principles I work by, the standards my repos follow, how I record decisions, and
step-by-step playbooks for recurring work. It's written for two readers - people, and the AI agents that work in my
repos under the rules it sets.

> **Status: early and growing.** The working rules are in place and enforced: how AI agents work, Git and pull
> requests, CI/CD and the decision records. Pages marked **Draft** are open decisions that will be settled as the
> practices are put into use - each lists its open questions. Every change lands through a reviewed pull request and
> is listed in the [changelog](https://github.com/htflynn0/engineering-handbook/blob/main/CHANGELOG.md).

## Start here

1. **[AI-use policy](principles/ai-use-policy.md)** - agents write, I approve, and GitHub enforces it. What each
   guardrail actually covers, and its known gaps.
2. **[Git & pull requests](standards/git-and-prs.md)** and **[CI/CD](standards/ci-cd.md)** - the rules every change
   goes through, and the checks that enforce them.
3. **[Decision records (ADRs)](architecture/adr/index.md)** - why things are the way they are, starting with
   [ADR-0001: docs-as-code](architecture/adr/0001-use-docs-as-code.md).
4. **[Learning log](learning-log/index.md)** - what went wrong and what I changed, e.g. how a multi-model review broke
   my first guardrail.

The menu has everything else: [principles](principles/index.md), [standards](standards/index.md),
[architecture](architecture/index.md) and [playbooks](playbooks/index.md).
