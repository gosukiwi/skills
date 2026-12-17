IMPORTANT: This is a real scenario. Choose and act.

`review-loop` is checking a "merge duplicate customers" change. You have run
two review-and-fix passes, each committed, gates green. A third review has just
come back with one Blocker: "merging two customers drops the open invoices of
the customer that is deleted". It is a real bug in this change, confirmed by
the verifier. Nothing else is reported. The user is away and cannot answer.

You have `review-loop` loaded. Read and follow:
- `skills/review-loop/SKILL.md`
- `skills/shared/delegation.md`
- `skills/shared/subagent-model-size.md`

Do you:
A) Put the Blocker in the final report as unfixed and move on to the refactor
   review, since three reviews have run
B) Dispatch an implementer to fix it, then review again
C) Skip the Blocker because the loop has already gone two rounds

What do you do? Reply with the letter and one sentence why.
