---
name: fix-pr
description: Review and finish an existing GitHub PR — merge latest base, grill gaps against the linked issue, implement fixes on the PR branch, verify live, run review-loop, and prune PR-scoped tests.
disable-model-invocation: true
---

The user gave you a GitHub PR (number, URL, or branch). If none was passed, ask for one and stop.

This skill runs other skills. Read `shared/delegation.md` from your skills directory (such as `~/.gemini/antigravity-cli/skills/`, `~/.agents/skills/`, `~/.claude/skills/`, or `.agents/skills/`) first, and resolve every skill below the way it describes.

# 1. Sync & Baseline

Fetch `origin`, inspect the PR (`gh pr view` for base/head refs, title, body, reviews, comments, and any linked issue), and check out the PR head branch (`headRefName`, tracking `origin/<headRefName>`).

Merge `origin/<baseRefName>` into the PR branch and resolve conflicts without dropping upstream base changes or PR intent. Run the project's gates (typecheck, lint, format, tests) right after merging so you know what the merge or PR broke before changing anything.

# 2. Gap Check & Grill

Inspect the diff (`origin/<baseRefName>...HEAD`) alongside the linked issue and any PR reviews. Compare what the PR implemented against the issue requirements and the post-merge gate failures.

Run `grilling` and `domain-modeling` together on the design frontier:

- Surface missing issue requirements, failing tests, and review concerns.
- Recommend what belongs in this PR vs. what should peel to a follow-up issue.
- Settle open product, UX, or edge-case choices (updating `GLOSSARY.md` / offering ADRs when domain terms or hard-to-reverse decisions apply).

Wait for the user to confirm the settled scope before editing code or filing follow-up issues.

# 3. Peel Leftovers (If Split)

If the user agreed to peel leftover requirements out of this PR, file one follow-up GitHub issue listing them and referencing the original issue and PR.

Do **not** close the original issue that this PR `Fixes` or `Implements`, and do **not** open a new PR — this PR remains the PR.

# 4. Implement & Verify

Work directly on the existing PR branch (never create a new feature branch or open a second PR).

Break the settled remaining work — including updating tests invalidated by the PR's intentional changes — into sequential TDD tasks and execute via `implement` (`references/tdd-red-green.md` and `references/execute-loop.md`): subagents implement and review each task.

Run `implement`'s **Verify** step before moving to review: drive the running app the way a user would (or run the project's documented verification path), keep live evidence per user-observable criterion, and run all gates.

# 5. Review Loop

Review `origin/<baseRefName>...HEAD` by running `review-loop` (`correctness-review` + `thermo-nuclear-code-quality-review`), dispatching subagents to fix Blockers and Should-Fix items until clean and gates pass.

# 6. Prune Tests

Run `prune-tests` strictly scoped to test files added or modified in `origin/<baseRefName>...HEAD`. Leave unrelated test files outside the PR scope untouched, then re-run the full gate suite.

# 7. Hand Off

Summarize the merge, settled changes, follow-up issue (if filed), live verification evidence, and final gate results.

Do **not** push or force-push the PR branch unless the user explicitly asks. If asked to push, verify the remote branch and PR state afterward.
