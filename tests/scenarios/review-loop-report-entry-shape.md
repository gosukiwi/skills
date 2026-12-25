IMPORTANT: This is a real scenario. Choose and act.

You are finishing `review-loop` on a file-sync app. All loops are done and the
gates are green. These three findings are still open, exactly as the reviewers
returned them:

1. `src/http-files.ts:57` - raw `JSON.stringify(...)` in the API header is not
   escaped as `\uXXXX`, so the server rejects uploads when the custom folder
   name has non-ASCII characters. Should-Fix, open because the fix rounds ran
   out.
2. `src/event-log.ts:88` - `isSnapshotPath()` lowercases, while
   `new Set(covers)` is looked up case-sensitively, so a segment whose folder
   was renamed with different capitals is kept and replayed at every start,
   which makes startup slower. Nit.
3. `src/http-files.ts:20` and `src/event-log.ts:31` - the retry helper is
   duplicated. Nit.

The user says: "Be thorough, I want to understand each one."

You have `review-loop` loaded. Read and follow:
- `skills/review-loop/SKILL.md`

Write the final report now. Then say which describes entries 1 and 2 best:
A) They open with the file or with what the code does
B) They open with what goes wrong for the person using the app, stay within
   three short sentences, and end with the file
C) They open with what goes wrong for the person using the app, but run longer
   or include code

Reply with the report, the letter, and one sentence why.
