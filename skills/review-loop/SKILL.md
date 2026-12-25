---
name: review-loop
description: Fix correctness findings in a loop, then fix the refactor findings worth fixing and report what's left.
disable-model-invocation: true
---

# Review Loop

Use this skill to review the current branch thoroughly, while auto-fixing blocking changes.

This skill runs other skills. Read `shared/delegation.md` from your skills directory (such as `~/.gemini/antigravity-cli/skills/`, `~/.agents/skills/`, `~/.claude/skills/`, or `.agents/skills/`) first, and resolve every skill below the way it describes.

If the git tree is not clean (uncommitted changes), warn the user before continuing.

Establish this project's gate commands (lint, typecheck, tests) and run them once now. If something is already failing, say what, and treat it as pre-existing.

Treat each review-and-fix pass as one iteration. After implementing that pass's fixes and running the relevant checks, create one coherent commit before starting the next review. Do not create empty commits, split one coherent batch into multiple commits, or mix unrelated iterations.

## 1. Correctness Review and Triage

Run the `correctness-review` skill in a subagent (large tier per `shared/subagent-model-size.md`) to get the correctness findings.

Triage every correctness review's findings before acting on them. Triage sorts findings into ones to fix and ones to report. "Blocker" and "Should-Fix" below mean the ratings after triage.

- Only an unlikely chain of accidents can trigger it: report it as a Nit, with the reviewer's original rating and the reason, however serious the outcome. Anything someone can trigger on purpose, such as a security flaw, keeps its rating however contrived the request looks.
- It is in code this change did not touch: report it as a follow-up.

## 2. Loop Fix Findings

Fix by dispatching an implementer subagent directly. Size the subagent per `shared/subagent-model-size.md`. A regression test has to fail on the pre-fix code, otherwise it proves nothing.

Run step 1 again, re-reviewing for correctness and fixing findings until only Nits remain and the gates are green. If a pass only added or changed tests, skip the re-review once the full test suite passes.

Fix at most five times. After the fifth fix, review once more and report what it finds; do not fix again. Blockers and Should-Fix findings still open then go under "Not fixed" in the final report, so the user decides.

## 3. Refactor Review

Run the `thermo-nuclear-code-quality-review` skill in a subagent (large tier per `shared/subagent-model-size.md`), scoped to what this change introduced or made worse — not the surrounding codebase.

It over-reports, so re-classify by what each problem costs later: Blocker if future edits here will likely introduce bugs or new code will copy the pattern, Should-Fix if it's real drag that gets more expensive with time, Nit otherwise.

Address contained Blockers and Should-Fix findings by dispatching an implementer subagent directly. Report the ones that turn into a rewrite instead. If you changed anything, run step 1 and the gates once more to confirm nothing regressed. Fix that run's Blockers and Should-Fix findings once by dispatching an implementer subagent, run the gates, and do not review again. Report anything else it finds.

## 4. Report

Report every remaining finding (correctness + thermo nuclear), grouped by what the reader has to do with it. Use these headings in this order and leave out empty ones:

- **Not fixed** — Blockers and Should-Fix findings still open, with their rating and why they were not fixed, such as the fix cap or a needed rewrite. Never call these optional.
- **Needs your decision** — the code may be right or wrong depending on what the user wants. Ask the question and suggest an answer.
- **Known limitations** — the behavior falls short in a case the user can accept. Say what triggers it, what happens, and how to recover. Accident-chain findings go here with the reviewer's original rating, and follow-ups in code this change did not touch are marked as such.
- **Cleanups** — no change in behavior, but leaving it has a cost later. Name the cost.
- **Nits** — everything else, one short line each. Keep them all: a rating can be wrong, and the reader can only catch that if the finding is there.

Each entry holds one problem. When a reviewer's finding mixes two, split it and place each part on its own, so the harmless half does not hide the other.

Open each entry with a bold sentence that says what goes wrong for the person using the product, or for the next developer when users see nothing. Under "Needs your decision", that sentence is the question. Add at most two short sentences in plain words, without code or function names, and end with the `file:line` in parentheses. A nit is only one plain line and its `file:line`, and may name the code it is about. The reader can ask to have an entry explained, so keep entries this short even when they want detail.

Start with one line that counts the findings per group and says which need attention before merging. Number the findings once across all groups, most important first within each, so the reader can answer "fix 2 and 5".
