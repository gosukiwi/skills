---
name: slice
description: Scope a GitHub issue or stated brief to one PR — file a slice spec, peel leftover work onto a new issue, and close any original issue pointing at both. Use to slice work before implement.
disable-model-invocation: true
---

Accept a **GitHub issue** or an **ad-hoc scope/brief**. If neither, ask and stop. Never implement. A **slice** is the part of a request that fits one PR; move the rest to the tail and preserve the decisions behind both. Fetch an issue if given; a stated scope has no original issue to file or close.

# Decision Inventory

Before sizing, list in the session every decision from the request and discussion, with its reason: intent, behavior, defaults, exceptions, edge cases, constraints, exclusions, agreed checks and examples. Include rejected alternatives that explain a constraint. Track open questions separately; mark proposals and auto-answers. When resuming a tail, carry its decisions forward and flag conflicts with newer evidence.

Once scope is clear, map each item to the slice, a deferred feature, or both. Repeat shared constraints wherever a reader needs them. Summarize without pasting transcripts or dropping decisions.

# Size and Split

One issue is one PR: small enough for one agent session to hold the spec and later task coordination, shippable and testable on its own. Work that fails any test is oversized. Sizing alone never files an issue or closes the original.

For an oversized request, only the user picks between a slice plus tail, or the whole request in one PR. Before creating any issue, show both: slice 1's scope and what stays out, versus everything in one PR. Recommend the split and say why, then follow the answer:
- accept: the tail may be filed
- whole request in one PR: the slice is the whole request, no tail
- their own split: use it

# Slice Issue

Check your draft for inconsistencies and unresolved ambiguity. Don't guess: read the code to confirm, or ask the user when the code can't settle a product choice. Technical facts go in Design.

Draft a **new** issue that *is* this PR. Never write the spec onto an original issue; it remains the request. Narrow the title if needed. Body:

```markdown
## Goal
## Success Criteria
## Out of Scope
## Design
```

The body is a self-contained implementation brief: a fresh session must implement the slice without guessing or retrieving the conversation. Put every decision for this PR, including case-specific rules, in these four sections.

- **Success Criteria:** one falsifiable, observable outcome each. A criterion needing several "and"s is several criteria.
- **Out of Scope:** drive-by and proximity work a later implementer could take as their own job. Not the rest of the original request; that is the tail.
- **Design:** approach and decisions, with the reasons actually given, including why an alternative was rejected, and short examples that clarify syntax or behavior.

Name behavior, not code. Leave out file paths, function, helper and type names, and step-by-step changes; the implementer finds those in the repo. Name an identifier only when the decision is about it. Quote exact copy only when the user chose the wording; otherwise refer to the existing message. Do not write a task list.

# Peel the Tail

If the user accepted a split, draft **one** new issue for all deferred work. It preserves settled decisions and their reasons so the next session can design and slice without reopening them; it is not an implementation brief. Leave behavior the discussion did not settle open.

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

# Preservation Review

Before filing, use `shared/delegation.md` and `shared/subagent-model-size.md` to dispatch a fresh medium-tier reviewer for each draft, all at once. Give each reviewer the draft's role (slice or tail), title and body, and the mapped decision inventory plus this prompt. Exclude the conversation and sibling draft.

> Check this draft only for decision preservation against the inventory below. Do not write a complete implementation spec. Report only: inventory items missing from the draft, items placed in the wrong artifact, statements contradicting an inventory item, and behavior choices the inventory does not contain. Ignore technical facts about existing behavior and edge cases the inventory never settled; implementation covers those. Cite the inventory item and draft text. Do not edit or file anything.
>
> ROLE: <slice or tail>
> TITLE: <title>
> BODY:
> <draft>
> DECISION INVENTORY:
> <mapped inventory items>

Reconcile findings against the inventory, item by item at its mapped destination. Restore missing decisions, fix contradictions and mis-mappings, verify technical facts in the repo, and remove behavior choices the inventory does not support. If a needed product choice was never settled, ask the user for the slice or leave it open under Open questions in the tail. This is one preservation round: after revising, check each draft against the inventory yourself and file. Do not dispatch another reviewer or expand the drafts with unmentioned edge cases.

# File and Close

For an existing issue, keep its relevant metadata (tags, assignees) on both new issues; otherwise apply relevant existing repo tags. Add the "slice" tag to the slice and "tail" tag to the tail (create if needed).

File the slice first. If there is a tail, insert the new slice number in its opening line and file it next.

Then close an existing issue only after every successor exists, as not planned. The close comment names each by role: `Slice to implement: #<slice>.` and, if a tail was filed, `Leftover: #<tail>.`

Report the slice issue URL, tail URL if created, and whether an original issue was closed. Do not branch or open a PR.
