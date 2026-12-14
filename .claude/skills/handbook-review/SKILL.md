---
name: handbook-review
description: Run the four-reviewer, multi-model review of the handbook and write a dated report under reviews/.
disable-model-invocation: true
---

# Handbook review

Four reviewer agents, each on a different model and **lens**, review the handbook. You verify their findings, group
them, write a dated report, and the owner decides what to act on. Decisions go into `reviews/decisions.md`, which
every later review reads - that's how the review learns.

## Steps

### 1. Set the scope

Default: the whole repo. If the owner names an area or "since the last review", scope it to that: find the commit
in the latest report's header and list the files changed since (`git diff --name-only <commit>..HEAD`).
Done when you can state the scope in one line, and the current `HEAD` commit.

### 2. Run the reviewers

Start all four in parallel with the Agent tool, `subagent_type` set to each name:
`standards-reviewer`, `security-reviewer`, `reader-reviewer`, `agent-usability-reviewer`.
Give each the same brief: the scope, and "Follow `reviews/REVIEWING.md`."

If a reviewer fails (for example its model isn't available), re-run the same brief with the `model` override set to
another model, and note the substitution in the report.
Done when all four have returned findings in the `REVIEWING.md` format.

### 3. Verify every finding

Reviewers are sometimes wrong. For each finding, open the cited file and line and confirm the evidence and the
problem. Then sort it:

- **Confirmed** - the problem is real.
- **Dropped** - the evidence is wrong, or the problem is already handled. Write one line on why.
- **Already decided** - it matches a `decisions.md` entry and nothing has changed. Drop it, citing the entry.

Done when every finding has one of those three labels.

### 4. Group

Merge duplicates across reviewers (note which reviewers raised each). Group confirmed findings into themes the
owner can approve as one pull request each - **Group A**, **Group B**, ... - most severe group first.
Done when each confirmed finding sits in exactly one group.

### 5. Write the report

Create `reviews/YYYY-MM-DD.md` (today's date; add `-2` if one exists) from the [report template](report-template.md).
Done when the report has every group, every dropped finding with its reason, and the reviewers and models used.

### 6. Ask the owner

Show the groups in chat - one line per group with its findings' severities - and ask which to act on. Changes go
through the normal pull request process, one group per PR, starting with the report itself.

### 7. Record decisions

When the owner decides, add a row per finding to `reviews/decisions.md`: **accepted** (with the PR that does it,
added once it exists) or **declined** (with the owner's reason, in their words). Put this in the same PR as the
report or the group it belongs to.
Done when every confirmed and dropped finding of this review has a row.
