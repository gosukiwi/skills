---
name: slice
description: Scope a GitHub issue or stated brief to one PR — file a slice spec, peel leftover work onto a new issue, and close any original issue pointing at both. Use to slice work before implement.
disable-model-invocation: true
---

Accepts either a **GitHub issue** or an **ad-hoc scope/brief**. If neither was passed, ask and stop. Never implement.

A **slice** is the part of a request that fits one PR. Reduce scope by moving work to the tail. Preserve the decisions behind both parts.

If given an issue, fetch it. If given a stated scope, work from that text — do not file a placeholder "original" issue for it.

# Decision inventory

Before sizing, make a working inventory from the request and the discussion. Capture the intent, API and behavior, defaults, exceptions, edge cases, constraints, exclusions, agreed checks, examples and reasons for consequential choices. Include alternatives ruled out and why when that explains a constraint. Track open questions separately. Preserve which choices are proposals or auto-answers. When resuming a tail, carry its decisions forward and flag any conflict with newer evidence.

Once the scope is clear, map each item to the slice, the relevant deferred feature, or both. Repeat shared constraints wherever a reader needs them. Keep this inventory in the session. Summarize the discussion in the issues without pasting transcripts or dropping decisions for brevity.

# Size

One issue is one PR: small enough for one agent session to hold the spec and later task coordination; shippable on its own; testable on its own. Work that exceeds any of these is more than one PR can hold. The rule measures; it does not decide: no issue is created and no original is closed on this rule's authority alone.

# Ask before splitting

An oversized request has two shapes — a slice plus a tail, or the whole request in one PR — and only the user picks between them. Before creating any issue, show both: slice 1's proposed scope with the bullets that stay out, versus everything in one PR. Recommend the split and say why; an open question that names no options and no recommendation is not this ask. Follow the answer as settled: accept → the tail below may be filed; whole request in one PR → slice 1 is the entire request and there is no tail; a split of the user's own → that split.

# Slice issue

Review for inconsistencies and unresolved ambiguity. Don't guess: read the code to confirm, or ask the user when the code can't settle a product choice. Technical facts go in Design. Pre-write research does not replace this pass.

Draft a **new** issue that *is* this PR. Narrow the title if needed. When slicing an existing issue, keep its relevant metadata (tags, assignees, etc.); otherwise apply any relevant existing repo tags. Always add the "slice" tag (create if needed). Body:

```markdown
## Goal
## Success Criteria
## Out of Scope
## Design
```

Keep it high-level and unambiguous. Success Criteria must be falsifiable. Out of Scope is drive-by and proximity work a later implementer could take for its own job — not the rest of the original request (that is the tail). Design is approach and decisions — not file paths or type dumps.

The slice body must be a self-contained implementation brief. Put every decision for this PR, including each case-specific rule, in the four sections above. Give each observable outcome a falsifiable success criterion. In Design, explain consequential choices, including why an alternative was rejected, and keep short examples that clarify syntax or behavior. Use the reasons actually given. A fresh session must be able to implement the slice without guessing or retrieving the conversation.

Do not write a task list.

If an original issue exists, it remains the request; the slice spec is not written onto it.

# Peel the tail

If the user accepted a split, draft **one** new issue for all deferred work. The tail must support further design and slicing without reopening settled decisions. Preserve the same detail as the slice so the next session can resume without asking settled questions again.

Start with `Cut when scoping #<slice-issue>.` and a short statement of the remaining problem. Repeat this outline per feature, omitting empty sections:

```markdown
## <Feature>
### Goal
### Decisions
### Examples
### Agreed checks
### Exclusions
### Open questions
```

Keep the rules, trade-offs and reasons with each decision. Separate proposals from confirmed choices. Leave genuinely undecided points open. Never invent criteria to make a feature look ready for implementation. No parent, no blocked-by, no `Fixes` links.

When slicing an existing issue, keep its relevant metadata (tags, assignees, etc.); otherwise apply any relevant existing repo tags. Always add the "tail" tag (create if needed).

Skip the tail when no work remains.

# Independent handoff review

Before filing anything, use `shared/delegation.md` and `shared/subagent-model-size.md` to dispatch a fresh medium-tier reviewer for each draft. Give each reviewer only the draft’s role (slice or tail), title and body plus this prompt. Exclude the conversation, inventory and sibling draft. The reviewer works from the text alone: no tools, no repo reads. A fact it cannot confirm from the draft is a gap to report, not something to look up.

> Read this draft as your only brief. Do not open files or run tools. For a slice, what would you have to guess to implement or verify it? For a tail, can you tell which choices carry forward and which questions remain? Report only blocking gaps, as a short list: contradictions, ambiguous boundaries, missing examples, and checks that cannot be verified. Cite the relevant text. Do not edit or file anything.

Reconcile the feedback and each draft with the inventory. Check each item at its mapped destination, including facts a reviewer could not know were missing. Restore context from the discussion, verify technical facts in the repo and ask only about unresolved product choices needed for this slice. This is one reviewer round: check the revisions against the inventory yourself, and dispatch a new reviewer only when a revision changed a decision or a success criterion.

File the slice first. If there is a tail, insert the new slice number in its opening line and file it next.

# Close the original

If you sliced an existing issue, close the original only after the slice issue exists, and after the leftover issue exists when there is a tail. Close as not planned. The close comment names each successor by role: `Slice to implement: #<slice>.` and, if a tail was filed, `Leftover: #<tail>.`

A close comment that omits the leftover while a tail exists is incomplete — file the leftover first.

When slicing an ad-hoc scope, there is no original issue to close — skip this step.

# Stop

Report the slice issue URL, the remainder issue URL if you created one, and (if an original issue existed) that the original is closed. Do not branch, implement, or open a PR.
