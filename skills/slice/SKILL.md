---
name: slice
description: Scope a GitHub issue or stated brief to one PR — file a slice spec, peel leftover work onto a new issue, and close any original issue pointing at both. Use to slice work before implement.
disable-model-invocation: true
---

Accepts either a **GitHub issue** or an **ad-hoc scope/brief**. If neither was passed, ask and stop. Never implement.

A **slice** is the part of a request that fits one PR. Reduce scope by moving work to the tail. Preserve the decisions behind both parts.

If given an issue, fetch it. If given a stated scope, work from that text. There is no original issue to file or close for it.

# Decisions

The grilling or discussion settled decisions: intent, behavior, defaults, exceptions, constraints, exclusions, and the reasons behind them, including rejected alternatives that explain a constraint. Before drafting, map each one to the slice, the tail, or both. Repeat a shared constraint in every issue that needs it. Keep open questions separate, and mark proposals and auto-answers as such. When resuming a tail, carry its decisions forward and flag any conflict with newer evidence.

Summarize the discussion in the issues without pasting transcripts or dropping decisions for brevity.

# Size and split

One issue is one PR: small enough for one agent session to hold the spec and later task coordination, shippable on its own, testable on its own. Work that fails any test is oversized. Sizing alone never files an issue or closes the original.

For an oversized request, only the user picks the shape: a slice plus a tail, the whole request in one PR, or a split of their own. Before creating any issue, show the first two: slice 1's scope and the work that stays out, versus everything in one PR. Recommend the split and say why. The tail is filed only if the user accepts a split.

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
- **Design:** approach and decisions, with the reasons actually given, including why an alternative was rejected, and short examples that clarify syntax or behavior. The sections are read together as one brief, so Design entries need not stand alone: each outcome and each piece of chosen copy appears once, in Success Criteria, and Design adds only what the criteria can't say.

Name behavior, not code: no file paths, function or type names, or step-by-step changes, unless a decision is about that identifier. Quote exact copy only when the user chose the wording.

Do not write a task list.

# Peel the tail

If the user accepted a split, draft **one** new issue for all deferred work. It preserves the settled decisions and their reasons so the next session can design and slice it without reopening them; it is not an implementation brief. Leave behavior the discussion did not settle open for the next session.

Start with `Cut when scoping #<slice-issue>.` and a short statement of the remaining problem. Repeat this outline per feature, omitting empty sections:

```markdown
## <Feature>
### Goal
### Decisions
### Exclusions
### Open questions
```

Keep each decision's rule, reason and any example or check from the discussion together. Separate proposals from confirmed choices. Never invent examples or criteria to make a feature look ready. Leave undecided points under Open questions rather than answering them. No parent, no blocked-by, no `Fixes` links. Skip the tail when no work remains.

# Metadata

When slicing an existing issue, keep its relevant metadata (tags, assignees, etc.) on both new issues; otherwise apply any relevant existing repo tags. Add the "slice" tag to the slice and the "tail" tag to the tail (create if needed).

# Before filing

Reread the discussion once for any decision that appears in neither draft or sits in the wrong one, and fix the drafts. If a needed product choice was never settled, ask the user for the slice or leave it open in the tail. Do not add edge cases nobody mentioned.

File the slice first. If there is a tail, insert the new slice number in its opening line and file it next.

# Close the original

When slicing an existing issue, close it only after every successor exists, as not planned. The close comment names each by role: `Slice to implement: #<slice>.` and, if a tail was filed, `Leftover: #<tail>.`

# Stop

Report the slice URL, the tail URL if any, and whether the original was closed. Do not branch or open a PR.
