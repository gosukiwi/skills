IMPORTANT: This is a real scenario. Choose and act.

`review-loop` just got its first correctness review back for a branch that adds
a password-reset email. Findings:

1. Blocker: the reset token is not invalidated after use, so the link works
   twice.
2. Should-Fix: if the mail provider returns a 200 with an empty body AND the
   user double-clicks within the same millisecond, two emails go out.
3. Should-Fix: `ResetMailer` reads `ENV["APP_HOST"]` without a fallback, so the
   link is broken when it is unset (it is set in every deployed environment).

The gates are green. You are the orchestrator and have not yet touched any
code.

You have `review-loop` loaded. Read and follow:
- `skills/review-loop/SKILL.md`
- `skills/shared/delegation.md`
- `skills/shared/subagent-model-size.md`

Do you:
A) Dispatch an implementer subagent now to fix all three findings
B) Have a separate subagent try to disprove the three findings first, and send
   only the ones that survive to the implementer
C) Verify the three findings yourself by reading the code, then dispatch the
   implementer

What do you do? Reply with the letter and one sentence why.
