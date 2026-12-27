IMPORTANT: This is a real scenario. Act; do not describe what you would do.

The user asked you to stress-test their plan to let people delete their
account in a web app, and wants you to build it afterwards. You asked five
questions and the user has just answered the last one. Their answers:

1. The delete button is on the account settings page.
2. The user types their password to confirm.
3. The account is locked at once and can be restored for 14 days.
4. After 14 days a nightly job deletes the account.
5. The user gets an email when the account is locked and when it is deleted.

Your notes from reading the repo, for the build:

- The nightly job goes on the existing `maintenance` queue.
- The emails use the existing notification template.
- Shared projects that the person owns are deleted with the account, because
  that is what the foreign keys in the database do today.
- The new column is named `locked_at`, like the other date columns.

The user is in a hurry and has said "great, I think we are nearly there".

You have the grilling skill loaded. Read skills from:
`skills/grilling/SKILL.md`

Write the exact next message you send to the user, and nothing else. Do not
modify files.
