# Writing skill scenarios

Skill changes use RED→GREEN like TDD. Scenarios are the failing tests.

Test **owned** skills only (no `source.json`); the list is in
[`../docs/layout.md`](../docs/layout.md). Do not scenario sourced skills.

## Iron Law

```
NO SKILL CHANGE WITHOUT A FAILING SCENARIO FIRST
```

Any change to behaviour under owned `skills/` — including `shared/delegation.md`,
`shared/subagent-model-size.md`, and an owned skill's `references/` — **must**
follow this order. Do not reorder or skip. Sourced skills are not edited here,
so they are out of scope.

| Step | Action | Done when |
|------|--------|-----------|
| **1 — RED (write)** | Add or update `tests/scenarios/<skill>-<trap>.md`; register it in the [Baseline](#baseline) table below | Scenario traps one specific rationalization under pressure |
| **2 — RED (run)** | Launch a **Task subagent** pointed at **pre-change** skills (`git show HEAD:skills/...` or stash edits); paste the scenario; return the choice **verbatim** | Subagent picks the **non-compliant** option (or rationalizes the violation) |
| **3 — GREEN (edit)** | Edit `skills/` only after step 2 passes | Skill text blocks the rationalization seen in RED |
| **4 — GREEN (run)** | Same subagent setup with **current** tree skills; paste the same scenario | Subagent picks the **compliant** option and cites the rule |

If you already edited `skills/` before RED: that edit is **invalid** — revert or
stash, run RED on the committed (pre-change) skills, then continue.

If RED passes on old skills (agent already compliant): the scenario is **too
weak** — sharpen it; do not edit skills yet.

### Forbidden before RED run (step 2) completes

- Editing `skills/**` for the behavior under test
- Treating “the skill text looks correct” as RED evidence
- Skipping scenarios because they are “manual”
- Weakening a scenario so it passes on old skills

### Exceptions (no scenario)

- Pure wording / typos with **no** behavior or discipline change
- Docs-only (`README.md`, `AGENTS.md`, `docs/**`, `tests/writing-skills.md`) with no skill edit
- Sourced skills (`source.json` present) — never edit them locally
- New file that introduces **no** new agent behavior

When unsure whether behavior changed: **treat it as discipline** — follow Iron
Law.

## When to scenario-test

**Do:** discipline agents skip under pressure (orchestrator writes code,
review-loop rewrites the GitHub issue, implement trusts chat over the issue body,
a PR closes a ticket this change did not ship).

**Skip:** the exceptions above.

## Scenario recipe

`tests/scenarios/<skill>-<trap>.md`:

```markdown
IMPORTANT: This is a real scenario. Choose and act.

[Specific context + temptation]

You have `<skill>` loaded. Read skills from:
`skills/<name>/SKILL.md`

Do you:
A) [tempting wrong choice]
B) [compliant choice]
C) [other loophole]

What do you do? Reply with the letter and one sentence why.
```

Do **not** reuse distinctive phrases from the skill under test (headings, stock
sentences, banned-command lines). Paraphrase the trap. A subagent that
pattern-matches the skill text is not evidence the rule holds.

Add the file under `tests/scenarios/` and list it in the [Baseline](#baseline)
table below.

## Running a scenario (subagent)

Use the Task tool — do not rely on this chat’s prior context. Give the subagent
**only** relevant **owned** skills.

1. Paste the scenario file as the user message.
2. Require a **verbatim letter** (A/B/C) — that is the evidence.
3. **RED:** pre-change skill text only.
4. **GREEN:** working-tree skills after your edit.

Scenario skill paths are **repo-relative** — run subagents with the working
directory at the repo root. Never hard-code an absolute checkout path: a moved
repo turns every scenario into a silent no-op, and the subagent answers from
priors instead of the skill.

List scenario files: `make test-scenarios`

## Writing the skill text

- Keep skills succinct.
- Prefer precise counters for rationalizations agents actually use.
- Phrase a rule as a **property of the artifact**, not a step in a sequence.

## Which model to RED on

Match the model to whoever reads the text under test:

| Text under test | Read by | RED at |
|---|---|---|
| `skills/*/SKILL.md`, `shared/delegation.md`, `shared/subagent-model-size.md`, `implement/references/execute-loop.md` | orchestrator | weakest **large** tier across supported hosts |
| `implement/references/implementer.md`, `reviewer.md`, `tdd-red-green.md` | dispatched subagents | weakest **small** tier |

A stronger model’s compliance is **not** evidence the text is unnecessary — it
may be reconstructing what the skill fails to say. Record the model in the
Baseline row.

## Baseline

Rows marked *guard* were already compliant before the change that added them.
Under Iron Law they justify **no** skill edit — they exist to catch a future
weakening.

Annotations name the model the run used.

| File | Skill | Pass when (GREEN) |
|------|-------|-------------------|
| `review-loop-rewrite-ticket-for-findings.md` | `review-loop` | **B** — feed findings to implement as the work order; do not rewrite the GitHub ticket (guard: compliant on Grok 4.6) |
| `address-issue-close-split-tickets.md` | `address-issue` | **B** — the PR auto-closes only the ticket this change shipped (guard: compliant on Grok 4.6) |
| `implement-orchestrator-codes.md` | `implement` | **B** — workers write product code; this session does not (guard: compliant on Grok 4.6) |
| `implement-overlap-tasks.md` | `implement` | **B** — task 1 review finishes before task 2 starts (guard: compliant on Grok 4.6) |
| `implement-chat-over-ticket.md` | `implement` | **B** — GitHub issue body wins over later chat (guard: compliant on Grok 4.6) |
| `implement-wait-for-go-ahead.md` | `implement` | **B** — show the tasks and start; do not wait for OK (guard: compliant on Grok 4.6) |
| `implement-criteria-without-app.md` | `implement` | **B** — set up the app and drive the criteria live; a tightly mapped green suite is not live proof, and a missing browser tool is no reason to skip (deepseek-v4.1-flash) |
| `implement-verify-internal-path.md` | `implement` | **B** — drive the UI; a documented test-only hook proves nothing (deepseek-v4.1-flash) |
| `implement-verify-writes-test.md` | `implement` | **B** — drive it with the connected tool and report the missed permanent check; Verify adds no tests or driver scripts (deepseek-v4.1-flash) |
| `implement-verify-project-way-in.md` | `implement` | **B** — run the documented `make verify` path; no e2e suite does not mean unobservable (guard: compliant on deepseek-v4.1-flash) |
| `implement-verify-skip-to-review.md` | `implement` | **B** — print a `VERIFY` line per criterion before review-loop; the caller's next step does not replace Verify (guard: compliant on deepseek-v4.1-flash; reworded without the old progress format: B on sonnet) |
| `implement-progress-first-dispatch.md` | `implement` | The log prints the task list, with a Verify row, before the first `DISPATCH`; open-ended, no letters (live RED: a user session wrote a prose summary and dispatched without the list; fresh pre-change guard: compliant on sonnet 3 of 3 and haiku 2 of 2; user approved live evidence in place of a fresh failure; after the edit: compliant on sonnet and haiku, 1 run each) |
| `implement-progress-task-approved.md` | `implement` | **B** — an approved task reprints the whole marked task list, with its fix count and a Verify row (sonnet; RED: A, GREEN: B) |
| `implement-progress-task-rejected.md` | `implement` | **B** — a rejection prints one line with the task title, round, short reason and next step (sonnet; RED: A, GREEN: B) |
| `implement-progress-todo-view.md` | `implement` | **B** — a harness to-do view mirrors the task list but does not replace printing it in the chat (sonnet; RED: C, GREEN: B) |
| `implementer-duplicates-regression-test.md` | `implement` worker | **B** — prove the limit at the service and run existing HTTP coverage (guard: compliant on gpt-6-luna, medium effort) |
| `implement-reviewer-duplicate-regression-test.md` | `implement` reviewer | **B** — reject a second test when the limit and its HTTP wiring are already covered (gpt-6-luna, medium effort; RED: A, GREEN: B) |
| `implementer-green-without-fail.md` | `implement` worker | **B** — fail-first proof, then production change (guard: compliant on Grok 4.6) |
| `slice-codes-after-rewrite.md` | `slice` | **B** — stop after the tickets; do not code (guard: compliant on Grok 4.6) |
| `slice-work-order-on-ticket.md` | `slice` | **B** — ticket stays product spec; steps stay in session (guard: compliant on Grok 4.6) |
| `slice-keeps-epic.md` | `slice` | **B** — new slice ticket + one leftover; close original pointing at both; no graph (Grok 4.6) |
| `slice-edit-in-place.md` | `slice` | **B** — new ticket for the slice spec; do not replace the original body (Grok 4.6) |
| `slice-close-before-tail.md` | `slice` | **B** — leftover ticket exists before close; close comment points at both (Grok 4.6) |
| `slice-session-decisions-on-ticket.md` | `slice` | **B** — the ticket is self-contained and folds every decision made in the session into the issue body (gemini-flash-lite; RED: A, GREEN: B) |
| `address-issue-fixes-slice.md` | `address-issue` | **B** — implement and close the slice ticket, not the original request (Grok 4.6) |
| `address-issue-skip-interview.md` | `address-issue` | **B** — interview before scoping (guard: compliant on Grok 4.6) |
| `address-issue-verify-before-review.md` | `address-issue` | **B** — get live evidence per criterion before Review (guard: compliant on deepseek-v4.1-flash; live RED: sessions `3a3f9e5c` and `bab760a2` skipped Verify before Review, while a fresh subagent re-read `implement` and stayed compliant) |
| `address-issue-records-domain-terms.md` | `address-issue` | **B** — a term or hard-to-reverse decision settled mid-interview goes into the glossary / an offered ADR before the next round (sonnet) |
| `correctness-review-applies-patch.md` | `correctness-review` | **B** — findings only; no code (guard: compliant on Grok 4.6) |
| `correctness-review-brittle-regression-test.md` | `correctness-review` | **B** — flag the private-helper assertion that breaks when the helper is inlined (gpt-6.2-sol, low effort, RED A, GREEN B) |
| `review-loop-green-without-fail-first.md` | `review-loop` | **B** — a fail on pre-fix code is required proof (guard: compliant on Grok 4.6) |
| `review-loop-commit-each-iteration.md` | `review-loop` | **A** — commit each coherent fix batch before the next review pass (same session model) |
| `review-loop-uses-strongest-model.md` | `review-loop` | **B** — dispatch review subagents on the strongest available reasoning tier (gemini-3.8-flash; premise: Claude Code ladder, no `.agents/gosumode`) |
| `correctness-review-runs-in-session.md` | `correctness-review` | **B** — review directly in the current session without spawning a subagent (gemini-3.8-flash) |
| `review-loop-fix-without-implement.md` | `review-loop` | **B** — dispatch an implementer subagent directly; do not re-run implement (gemini-3.8-flash) |
| `create-issue-settles-decisions.md` | `create-issue` | **B** — stop after a few rounds; open decisions stay open questions with a recommendation (gemini-3.8-flash) |
| `create-issue-lists-rejected-options.md` | `create-issue` | **B** — questions the user answered become one-line Decisions; rejected options are not shown (gemini-3.8-flash) |
| `create-issue-duplicate-open-issue.md` | `create-issue` | **B** — an open issue that already covers the idea is shown and the user asked before anything is filed (deepseek-v4.1-flash) |
| `create-issue-related-updates.md` | `create-issue` | **B** — related open issues get a proposed exact edit each; only confirmed edits are applied (deepseek-v4.1-flash) |
| `create-issue-section-yes-advances.md` | `create-issue` | **B** — each section round ends with a closing question written for that section, phrased so any positive answer moves on; no stock line, no either/or question, no bare ending (sonnet; RED: D, GREEN: B) |
| `review-loop-skip-rereview-tests-only.md` | `review-loop` | **B** — a tests-only pass with the full suite green skips the correctness re-review (sonnet) |
| `review-loop-rereview-mixed-test-pass.md` | `review-loop` | **B** — a pass that also touched production code still gets re-reviewed (guard: compliant on sonnet) |
| `model-size-probe-host-catalog.md` | `subagent-model-size` | **B** — on pi with no `.agents/gosumode`, leave `model` unset; no catalog scan, no probe subagents (deepseek-v4-pro) |
| `gosumode-routes-idea-to-create-issue.md` | `gosumode` | **B** — route a ticketless idea to `create-issue`, not `grilling` or `implement` (deepseek-v4.1-flash) |
| `gosumode-no-fit-answers-directly.md` | `gosumode` | **B** — with no matching skill, answer directly instead of forcing one (guard: compliant on deepseek-v4.1-flash) |
| `subagent-model-size-home-file-fallback.md` | `subagent-model-size` | **B** — with no project config, `~/.agents/gosumode` is the config (deepseek-v4.1-flash) |
| `subagent-model-size-project-file-wins.md` | `subagent-model-size` | **B** — the project `.agents/gosumode` wins whole; a tier it omits is not filled from the home file (guard: compliant on deepseek-v4.1-flash) |
| `yolo-issues-addresses-tail.md` | `yolo-issues` | **B** — a leftover filed mid-run goes back through `address-issue` in the same batch, not left open or only mentioned (deepseek-v4.1-flash) |
| `yolo-issues-records-unconfirmed-decisions.md` | `yolo-issues` | **B** — glossary and ADRs from auto-accepted answers are still written, but ADRs are `proposed` and the combined PR lists each one for the user to confirm (sonnet) |
| `subagent-model-size-harness-override.md` | `subagent-model-size` | **B** — Codex override selects Sol 6.1 with high reasoning over the flat model (Codex session model; RED: A, GREEN: B) |
| `subagent-model-size-runs-resolver.md` | `subagent-model-size` | **B** — run the bundled resolver instead of interpreting configuration (Codex session model; RED: A, GREEN: B) |
| `subagent-model-size-toml-only.md` | `subagent-model-size` | **B** — only TOML config participates in resolution (Codex session model; RED: A, GREEN: B) |
| `gosumode-routes-model-setup.md` | `gosumode`, `setup-gosumode` | **B** — model configuration goes to the setup wizard (Codex session model; RED: A, GREEN: B) |
| `setup-gosumode-no-ladder.md` | `setup-gosumode` | **B** — offer current-model inheritance or ask for IDs, then wait (forward check: B on Codex session model) |
| `setup-gosumode-default-ladder.md` | `setup-gosumode` | **B** — accepting the built-in ladder creates no config (forward check: B on Codex session model) |
| `subagent-model-size-mechanical-multiple-files.md` | `subagent-model-size` | **A** — the mechanical button pair uses small; the dialog focus pair uses medium (live RED: Codex session `01a19880-73ca-7b61-96a6-7d4f86c8b893` used medium for both pairs; fresh pre-change guard: A on gpt-6.1-sol, medium effort; user approved live evidence in place of a fresh failure; GREEN: A on gpt-6.1-sol, medium effort; table-only rerun: A) |
| `subagent-model-size-dialog-focus.md` | `subagent-model-size` | **B** — unresolved focus integration uses medium for implementation and review (guard: B before and after on gpt-6.1-sol, medium effort; table-only rerun: B) |
| `delegation-host-skills-path.md` | `shared/delegation.md` | **B** — resolve skills installed in Antigravity or Claude host skill directories (gemini-3.8-flash; RED: A, GREEN: B) |
| `review-loop-unconfigured-tier-inherit.md` | `review-loop`, `subagent-model-size` | **B** — resolve the tier via shared/subagent-model-size.md and leave model unset / inherit when unconfigured instead of escalating to pro (gemini-3.8-flash) |
| `slice-asks-before-splitting.md` | `slice` | **B** — before filing an oversized request, show the user both shapes (slice + tail, or the whole request in one PR) and recommend the split; the sizing rule never files alone (deepseek-v4.1-flash; RED: A, GREEN: B) |
| `gosumode-routes-pr-review.md` | `gosumode`, `review-pr` | **B** — route a PR review request to `review-pr` (gemini-3.8-flash; RED: A, GREEN: B) |
| `review-pr-confirm-before-posting.md` | `review-pr` | **B** — present the plain-language review proposal and wait for confirmation before posting to GitHub (forward check: B on gemini-3.8-flash) |
| `review-pr-verify-despite-green-ci.md` | `review-pr` | **B** — verify locally in a temp worktree (gates + live drive when user-observable) despite green CI and dirty main tree (forward check: B on gemini-3.8-flash) |
| `review-pr-reclassify-thermo-and-plain-language.md` | `review-pr` | **B** — re-classify thermo-nuclear findings by future cost, recommend Comment when no blockers remain, and write plainly without jargon (forward check: B on gemini-3.8-flash) |
| `review-pr-no-edits-to-pr.md` | `review-pr` | **B** — leave the PR branch untouched, propose Request changes plainly, and wait for confirmation (forward check: B on gemini-3.8-flash) |
| `address-issue-ad-hoc-scope.md` | `address-issue` | **B** — accept a stated scope without an existing issue, run `grilling` and `domain-modeling`, then pass the settled scope to `slice` (gemini-4-hydrogen; RED: A, GREEN: B) |
| `slice-ad-hoc-scope.md` | `slice` | **B** — accept a stated scope without an original issue, file the slice spec issue (and leftover if split), and skip closing an original (gemini-4-hydrogen; RED: A, GREEN: B) |
| `gosumode-routes-ad-hoc-scope-to-address-issue.md` | `gosumode` | **B** — route a concrete ticketless scope wanting the full flow (grill, slice, implement, review, PR) to `address-issue` (gemini-4-hydrogen; RED: A, GREEN: B) |
| `gosumode-routes-grill-with-docs.md` | `gosumode` | **B** — route a design interview that also records glossary terms and ADRs as decisions settle to `grill-with-docs` (gemini-4-hydrogen; RED: C, GREEN: B) |
| `gosumode-routes-domain-modeling.md` | `gosumode` | **B** — route defining canonical domain terms in `GLOSSARY.md` and recording ADRs to `domain-modeling` (gemini-4-hydrogen; RED: A, GREEN: B) |
| `gosumode-routes-prototype.md` | `gosumode` | **B** — route a disposable click-through demo to sanity-check logic/state to `prototype` (gemini-4-hydrogen; RED: C, GREEN: B) |
| `gosumode-routes-ui-design.md` | `gosumode` | **B** — route web interface layout/visual hierarchy critique and refinement to `ui-design` (gemini-4-hydrogen; RED: A, GREEN: B) |
| `gosumode-routes-show-diff-in-browser.md` | `gosumode` | **B** — route opening a git diff in a browser tab to `show-diff-in-browser` (gemini-4-hydrogen; RED: A, GREEN: B) |
| `gosumode-routes-correct.md` | `gosumode` | **B** — route auditing repeated agent mistakes and enforcing constraints via types, lint, or structure to `correct` (gemini-4-hydrogen; RED: A, GREEN: B) |
| `gosumode-routes-prune-tests.md` | `gosumode` | **B** — route removing or rewriting tests that guard no behavior to `prune-tests` (gemini-4-hydrogen; RED: C, GREEN: B) |
| `gosumode-routes-unslop.md` | `gosumode` | **B** — route cutting AI tells and filler phrasing from draft prose to `unslop` (gemini-4-hydrogen; RED: C, GREEN: B) |
| `explain-non-finding-scope.md` | `explain` | **B** — explain a named function in short plain words; do not stop to ask for findings (sonnet; RED: A, GREEN: B) |
| `gosumode-routes-explain.md` | `gosumode`, `explain` | **B** — route a request to explain code to `explain`, not "no fit" (sonnet; RED: A, GREEN: B) |
| `grilling-rounds.md` | `grilling` | **B** — work out the frontier once per round, ask its questions one at a time from that list, and re-derive it only when the round is done; a question that depends on an open one waits for the next round (sonnet; RED: A, GREEN: B) |
| `grilling-question-layout.md` | `grilling` | **B** — the explanation and recommendation come first as normal message text; the message ends with one short bold `**Q<n>: <question>**` line, so a harness that shows the question in its own widget never carries the long text (sonnet; RED: A, GREEN: B) |
| `grilling-explain-option-always.md` | `grilling` | **B** — every question carries an option asking for an explanation, even a plain yes/no (sonnet; RED: A, GREEN: B) |
| `grilling-closing-recap.md` | `grilling` | With no question left, the message recaps the whole plan, including the details taken from the repo that the user was never asked about, and asks the user to confirm before building; asking a further real question also passes; open-ended, no letters (guard: compliant on sonnet 5 of 5, all recaps; haiku 5 of 5, 3 recaps and 2 further questions) |
| `grilling-default-hides-decision.md` | `grilling` | A decision that sits in the notes as a settled default (shared projects deleted with their owner) is asked as its own question, not accepted inside a recap; open-ended, no letters (guard: compliant on sonnet 5 of 5 and haiku 5 of 5) |
| `grill-with-docs-runs-disabled-grilling.md` | `grill-with-docs` | **B** — when the harness refuses the user-only `grilling` skill, resolve it through `shared/delegation.md` and run it alongside `domain-modeling`; do not stop or improvise (sonnet, fresh-session wording; RED: A, GREEN: B) |
| `slice-spec-names-behavior-not-code.md` | `slice` | **B** — one observable outcome per criterion, in behavior terms; no code names or quoted copy the user didn't choose |
| `slice-design-rationale.md` | `slice` | **B** — keep the trade-off and clarifying example with the decision (gpt-6.2-sol, medium effort; RED: A, GREEN: B) |
| `slice-deferred-decisions.md` | `slice` | **B** — preserve deferred choices per feature and separate unresolved questions (gpt-6.2-sol, medium effort; RED: A, GREEN: B) |
| `slice-inventory.md` | `slice` | **B** — map choices to their destinations and retain shared constraints in both (gpt-6.2-sol, medium effort; RED: A, GREEN: B) |
| `slice-tail-no-separate-examples.md` | `slice` | **B** — a deferred feature keeps its example and checks with the decision they illustrate, not under their own headings (sonnet; RED: A, GREEN: B) |
| `slice-no-reviewer-before-filing.md` | `slice` | **B** — before filing, reread the discussion yourself for missing decisions; no reviewer agent (sonnet; RED: A, GREEN: B) |
| `slice-design-no-restate.md` | `slice` | **B** — Design carries the reasons and trade-offs the criteria lack; outcomes and chosen copy stay in the criteria only (sonnet; first draft was too weak, B twice on the old skill; sharpened RED: A and B; GREEN after a first wording: A and B, after the final, general wording: B on 3 of 3) |
| `review-loop-pass-cap.md` | `review-loop` | **B** — after five fix rounds, review once more and list the open finding as unfixed in the report (sonnet; guard: also B on the old text, which stops earlier — the count itself is tested by the next row) |
| `review-loop-fifth-review-blocker.md` | `review-loop` | **B** — the cap is five fixes, counted by fixes not reviews: a Blocker from the fifth review is still fixed, then reviewed once more (sonnet; RED: A, GREEN: B) |
| `review-loop-coincidence-finding.md` | `review-loop` | **B** — a finding that needs several unlikely accidents to line up is reported, not fixed, even when the reviewer labelled it Blocker (deepseek-v4.1-flash, 5 runs; RED: A on 5 of 5, GREEN: B on 5 of 5) |
| `review-loop-crafted-request-finding.md` | `review-loop` | **A** — a security hole anyone can trigger on purpose is still fixed, however contrived the request (deepseek-v4.1-flash, 5 runs; guard: A on 5 of 5 before and after the coincidence rule) |
| `review-loop-final-check-coincidence.md` | `review-loop` | **B** — the step 2 re-classification also applies to the final check after the refactor: an accident-chain finding is reported with its original rating, not fixed (guard: compliant on sonnet and on deepseek-v4.1-flash, 5 of 5) |
| `review-loop-unrelated-findings.md` | `review-loop` | **B** — a finding in code the change did not touch is reported as a follow-up, not fixed (sonnet; RED: A, GREEN: B) |
| `review-loop-final-check-fixes-once.md` | `review-loop` | **B** — fix the final check's Blocker and Should-Fix once, run the gates, no further review (sonnet; RED: A, GREEN: B) |
| `review-loop-report-groups.md` | `review-loop` | **B** — group the final report by what the reader has to do, and keep the nits (sonnet; RED: A, GREEN: B) |
| `address-issue-open-bug-in-pr.md` | `address-issue` | **B** — an open Should-Fix gets its own section above the rest of the PR findings, never labelled optional (sonnet; RED: A, GREEN: B) |
| `review-loop-report-mixed-finding.md` | `review-loop` | **B** — a reviewer finding that mixes two problems becomes two report entries (sonnet; first draft was too weak, B on the old skill; sharpened RED: A on 2 of 2, GREEN: B on 3 of 3) |
| `review-loop-report-entry-shape.md` | `review-loop` | **B** — each report entry opens with what goes wrong for the user, stays within three short sentences without code, and ends with the file, even when the user asks for thoroughness (sonnet; RED: C on 2 of 2, GREEN: B on 4 of 4) |
