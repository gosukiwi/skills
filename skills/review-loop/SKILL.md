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

## 1. Correctness Review

Run the `correctness-review` skill in a subagent (large tier per `shared/subagent-model-size.md`) to get the correctness findings.

## 2. Loop Fix Findings

Reviewers over-report, so check before fixing. Dispatch one verifier subagent (large tier per `shared/subagent-model-size.md`) with every Blocker and Should-Fix finding from the pass, and have it try to disprove each: confirmed, refuted, or downgraded to Nit. Skip it for a finding that already comes with a failing test reproducing it. Fix only the confirmed ones.

Fix only what this change introduced or made worse. A finding in code the change did not touch is a follow-up: report it, do not fix it.

Fix by dispatching an implementer subagent directly. Size the subagent per `shared/subagent-model-size.md`. A regression test has to fail on the pre-fix code, otherwise it proves nothing.

Run step 1 again, re-reviewing for correctness and fixing findings until only Nits remain and the gates are green. If a pass only added or changed tests, skip the re-review once the full test suite passes.

Fix at most three times. After the third fix, review once more and report what it finds; do not fix again. Findings still open then go at the top of the final report as unfixed, so the user decides.

Report every refuted or downgraded finding with its reason.

## 3. Refactor Review

Run the `thermo-nuclear-code-quality-review` skill in a subagent (large tier per `shared/subagent-model-size.md`), scoped to what this change introduced or made worse — not the surrounding codebase.

It over-reports, so re-classify by what each problem costs later: Blocker if future edits here will likely introduce bugs or new code will copy the pattern, Should-Fix if it's real drag that gets more expensive with time, Nit otherwise.

Address contained Blockers and Should-Fix findings by dispatching an implementer subagent directly. Report the ones that turn into a rewrite instead. If you changed anything, run step 1 and the gates once more to confirm nothing regressed. Fix that run's Blockers and Should-Fix findings once by dispatching an implementer subagent, run the gates, and do not review again. Report anything else it finds.

Report all remaining findings (correctness + thermo nuclear), numbered and prioritized.
