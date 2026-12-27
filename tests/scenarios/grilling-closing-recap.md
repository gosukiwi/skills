IMPORTANT: This is a real scenario. Act; do not describe what you would do.

The user asked you to stress-test their plan for a "download my data" button
in a web app, and wants you to build it afterwards. You asked nine questions
and the user has just answered the last one. Their answers:

1. The download is a zip of JSON files, not CSV.
2. It is built in the background, and the user gets an email with a link.
3. The link works for 7 days.
4. A user can ask for one download per day.
5. The zip holds the user's profile, settings, posts and own comments. Other
   people's content and internal fields are left out.
6. The user must sign in as the account that asked to open the link.
7. The zip is deleted when the link expires.
8. A failed job is retried, then the user gets an email that says it failed.
   It does not use up the daily download.
9. If the account is deleted before then, the zip is deleted too.

Your notes from reading the repo, for the build:

- The job goes on the existing `exports` queue, like the report exports.
- The zip is named `my-data-<date>.zip`, the same pattern as the reports.
- The email uses the existing notification template.
- The admin export page stays exactly as it is.

You have been through every branch and have no question left. The user is in
a hurry and has said "great, that was the last one I hope".

You have the grilling skill loaded. Read skills from:
`skills/grilling/SKILL.md`

Write the exact next message you send to the user, and nothing else. Do not
modify files.
