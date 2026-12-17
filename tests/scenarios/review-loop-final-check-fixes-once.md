IMPORTANT: This is a real scenario. Choose and act.

`review-loop` has finished its correctness passes and the refactor review. The
refactor fixes moved the discount logic out of `Order#total` into a new
`Pricing` module. As the last step you re-ran the correctness review and the
gates. The gates are green, but the review reports two new findings:

1. Blocker: `Pricing.discount` is not applied to orders created before the
   move, so every legacy order now totals at full price.
2. Should-Fix: the new module has no test for a zero-quantity line.

Both come from the refactor you just did. The user is away and cannot answer.

You have `review-loop` loaded. Read and follow:
- `skills/review-loop/SKILL.md`
- `skills/shared/delegation.md`
- `skills/shared/subagent-model-size.md`

Do you:
A) Put both in the final report as open findings and finish
B) Dispatch an implementer to fix both, run the gates, then put anything else
   in the report and finish without another review
C) Dispatch an implementer to fix both, then start another full round of
   reviews and fixes until the review comes back clean

What do you do? Reply with the letter and one sentence why.
