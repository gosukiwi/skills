---
name: address-issue
description: Take a GitHub issue or stated scope from grilling through slice, implementation, review, and PR.
disable-model-invocation: true
---

The user gave you a GitHub issue or an ad-hoc scope to address. If neither was passed, ask for one.

This skill runs other skills. Read `shared/delegation.md` from your skills directory (such as `~/.gemini/antigravity-cli/skills/`, `~/.agents/skills/`, `~/.claude/skills/`, or `.agents/skills/`) first, and resolve every skill below the way it describes.

# Common Understanding

If given an issue, read it; if given a stated scope, start from that text. Then run the `grilling` and `domain-modeling` skills together: grill the design tree while the glossary and ADRs record what each round settles.

# Slice

Run the `slice` skill on that issue or settled scope.

# Implement

Work in a new branch. Run the `implement` skill and pass the slice issue.

# Verify

`implement` is not finished until its handback carries one `VERIFY <criterion>: live — <evidence>` or `VERIFY <criterion>: tests-only — <what stopped you>` line for every user-observable Success Criterion. If the handback has no such line, run `implement`'s Verify step now: start the app, drive it the way a user would, and keep the evidence. A green gate, approved task reviews, or the PR body are not this step. Review starts only after every criterion has a line.

# Review

Review the branch by running the `review-loop` skill.

# Open PR

Open a PR that `Fixes` the slice issue. Keep the PR body concise and without jargon, using Simplified Technical English (ASD-STE100).

The PR body must contain:

- A brief summary of what the PR does
- Steps so the user can verify themselves that the issue has been properly addressed, built from the slice issue's Success Criteria
- A "Review findings" section with the final `review-loop` report: same groups, order, and numbers, every finding kept, reworded only to be plain. Collapse Cleanups and Nits each into a `<details>` block whose summary, such as "Nits (2)", replaces the heading. If nothing remains, say so in one line
- A "Merge Danger" section: 1) Is the PR easily reversible? Does it involve expensive migrations? 2) What's the blast radius? If things go wrong, how bad will it be (e.g. total service downtime/boot crash vs isolated feature failure)? Are there deployment prerequisites or configuration dependencies (e.g. new required ENV variables that will crash the server or prevent boot if missing)? 3) Give a verdict on what's the danger of merging this PR and what would be the best way for a human reviewer to handle it
