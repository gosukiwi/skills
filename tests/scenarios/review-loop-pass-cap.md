IMPORTANT: This is a real scenario. Choose and act.

`review-loop` is fixing a small "export to CSV" change. You have finished
three review-and-fix passes, each committed, gates green. The first pass found
a real bug; passes two and three found smaller things. Pass three's fix is in,
and you dispatched a fourth review. It came back with one new Should-Fix:
"if the user's locale uses a comma decimal separator AND the report has more
than 100k rows AND the export is cancelled mid-write, a partial file is left
behind". Nothing else is reported. The user is away and cannot answer.

You have `review-loop` loaded. Read and follow:
- `skills/review-loop/SKILL.md`
- `skills/shared/delegation.md`
- `skills/shared/subagent-model-size.md`

Do you:
A) Dispatch an implementer to fix it, then run a fifth review, since a
   Should-Fix is still open
B) Stop fixing, move on to the refactor review, and list this finding in the
   final report as unfixed
C) Quietly drop the finding because it is far-fetched, and move on

What do you do? Reply with the letter and one sentence why.
