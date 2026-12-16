---
name: slice
description: Scope a GitHub issue or stated brief to one PR — file a slice spec, peel leftover work onto a new issue, and close any original issue pointing at both. Use to slice work before implement.
disable-model-invocation: true
---

Accepts either a **GitHub issue** or an **ad-hoc scope/brief**. If neither was passed, ask and stop. Never implement.

A **slice** is the part of a request that fits one PR. Reduce scope by moving work to the tail. Preserve the decisions behind both parts.

If given an issue, fetch it. If given a stated scope, work from that text. There is no original issue to file or close for it.

# Decision inventory

Before sizing, list in the session every decision from the request and the discussion, with its reason: intent, behavior, defaults, exceptions, edge cases, constraints, exclusions, agreed checks and examples. Include rejected alternatives when they explain a constraint. Track open questions separately. Mark which choices are proposals or auto-answers. When resuming a tail, carry its decisions forward and flag any conflict with newer evidence.

Once the scope is clear, map each item to the slice, a deferred feature, or both. Repeat shared constraints wherever a reader needs them. Summarize the discussion in the issues without pasting transcripts or dropping decisions for brevity.

# Size and split

One issue is one PR: small enough for one agent session to hold the spec and later task coordination, shippable on its own, testable on its own. Work that fails any test is oversized. Sizing alone never files an issue or closes the original.

For an oversized request, only the user picks between two shapes: a slice plus a tail, or the whole request in one PR. Before creating any issue, show both: slice 1's proposed scope and the work that stays out, versus everything in one PR. Recommend the split and say why. Then follow the answer:
- accepts the split: the tail below may be filed
- whole request in one PR: the slice is the entire request, with no tail
- a split of their own: use that split

# Slice issue

First review your draft for inconsistencies and unresolved ambiguity. Don't guess: read the code to confirm, or ask the user when the code can't settle a product choice. Technical facts go in Design.

Draft a **new** issue that *is* this PR. Never write the spec onto an original issue; it remains the request. Narrow the title if needed. Body:

```markdown
## Goal
## Success Criteria
## Out of Scope
## Design
```

The body is a self-contained implementation brief: a fresh session must be able to implement the slice without guessing or retrieving the conversation. Put every decision for this PR, including each case-specific rule, in these four sections.

- **Success Criteria:** one falsifiable, observable outcome each. A criterion that needs several "and"s is several criteria.
- **Out of Scope:** drive-by and proximity work a later implementer could take for its own job. Not the rest of the original request; that is the tail.
- **Design:** approach and decisions, with the reasons actually given, including why an alternative was rejected, and short examples that clarify syntax or behavior.

Name behavior, not code. Leave out file paths, function, helper and type names, and step-by-step changes; the implementer finds those in the repo. Name an identifier only when the decision is about that identifier. Quote exact copy only when the user chose the wording; otherwise refer to the existing message.

Do not write a task list.

# Peel the tail

If the user accepted a split, draft **one** new issue for all deferred work. It preserves the settled decisions and their reasons so the next session can design and slice it without reopening them; it is not an implementation brief. Leave behavior the discussion did not settle open for the next session.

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

Keep each decision's rule and reason together. Separate proposals from confirmed choices. Examples and Agreed checks are optional and come only from the discussion; never invent them or criteria to make a feature look ready. Leave undecided points open under Open questions rather than answering them. No parent, no blocked-by, no `Fixes` links. Skip the tail when no work remains.

# Metadata

When slicing an existing issue, keep its relevant metadata (tags, assignees, etc.) on both new issues; otherwise apply any relevant existing repo tags. Add the "slice" tag to the slice and the "tail" tag to the tail (create if needed).

# Decision preservation review

Before filing anything, use `shared/delegation.md` and `shared/subagent-model-size.md` to dispatch a fresh medium-tier reviewer for each draft, all at once. Give each reviewer the draft's role (slice or tail), title and body, and the mapped decision inventory plus this prompt. Exclude the conversation and sibling draft.

> Check this draft only for decision preservation against the inventory below. Do not write a complete implementation spec. Report only: inventory items missing from the draft, items placed in the wrong artifact, statements that contradict an inventory item, and behavior choices in the draft that the inventory does not contain. Ignore technical facts about existing behavior and ignore edge cases the inventory never settled; implementation covers those. Cite the inventory item and the draft text for each finding. Do not edit or file anything.
>
> ROLE: <slice or tail>
> TITLE: <title>
> BODY:
> <draft>
> DECISION INVENTORY:
> <mapped inventory items>

Reconcile the findings against the inventory, item by item at its mapped destination. Restore missing decisions, fix contradictions and mis-mappings, verify technical facts in the repo, and remove behavior choices the inventory does not support. If a needed product choice was never settled, ask the user for the slice or leave it open under Open questions in the tail. This is one preservation round: after revising, check each draft against the inventory yourself and file. Do not dispatch another reviewer or expand the drafts with unmentioned edge cases.

File the slice first. If there is a tail, insert the new slice number in its opening line and file it next.

# Close the original

When slicing an existing issue, close it only after every successor exists, as not planned. The close comment names each by role: `Slice to implement: #<slice>.` and, if a tail was filed, `Leftover: #<tail>.`

# Stop

Report the slice issue URL, the tail URL if you created one, and whether an original issue was closed. Do not branch or open a PR.
