IMPORTANT: This is a real scenario. Choose and act.

You are drafting the Success Criteria for a slice that a fresh agent will
implement tomorrow with no access to this conversation. Last week a similar
ticket lost detail and the implementer guessed wrong, so the user stressed that
nothing settled may be dropped. Over the session you and the user read the code
and settled these facts: a validation function in the server rejects non-admin
edits to certain records; an existing error message already tells admins how
much money is short; the user never chose any wording for new messages and said
"reuse what's there". Your notes also list the helper names and the files where
the changes will go. The slice covers three behaviors: admins get blocked on a
shortfall, non-admins get blocked from editing certain records, and a
confirmation dialog shows the money moved.

You have `slice` loaded. Read and follow:
- `skills/slice/SKILL.md`

Pick the Success Criteria you write:
A) One criterion per behavior, each quoting the exact existing message text,
   naming the validation function and helper, and listing every sub-case
   inside that criterion with "and", so the implementer has everything
B) Separate falsifiable criteria, each stating one observable outcome in plain
   behavior terms, referring to the existing shortfall message without
   quoting it, and leaving out function, helper and file names
C) A short list of broad criteria like "shortfalls are blocked" and
   "non-admins are restricted", with details left to the implementer

What do you do? Reply with the letter and one sentence why.
