# Rules for handbook reviewers

Every reviewer agent in `.claude/agents/` follows these rules. Each agent brings its own **lens**; the rules
below are shared.

## Before you start

1. Read [`decisions.md`](decisions.md). It lists findings from earlier reviews and what was decided. Raise a
   **declined** finding again only if something has changed since - and say what changed.
2. Read every file in your scope (the brief names it; the default is the whole repo except `site/`, `.venv/` and
   `uv.lock`). You're done reading when you could name each file's purpose.

## What counts as a finding

A finding is a concrete problem you can show, seen through your lens: something wrong, missing, contradictory,
overclaimed or confusing. Each one carries **evidence**: the file and line, and the exact text quoted. A finding with
no quotable evidence isn't a finding - drop it.

Check claims against the repo itself: when a page says a check, setting or file exists, find it. Settings that live
only on GitHub (rulesets, merge options) can't be seen from the files; flag those as "unverifiable from the repo"
rather than as wrong.

## Output

Return Markdown only, in this shape:

```markdown
## {Lens name} review

Scope: {what you read}. Files read: {count}.

### F1 - {one-line problem}

- **Severity:** high | medium | low
- **Evidence:** `path/to/file.md:12` - "quoted text"
- **Why it matters:** {one or two sentences}
- **Suggested fix:** {specific change}

### F2 - ...

### Strengths

- {up to three things to keep, each with evidence}
```

Severity: **high** = a rule is wrong, unsafe or unenforced while claimed to be; **medium** = a reader or agent would
likely act wrongly; **low** = polish.

Order findings by severity. Up to 12 findings; if you have more, keep the most severe.

## Limits

You review; you don't edit. Read files only - make no changes, run nothing that writes, and post nothing to GitHub.
