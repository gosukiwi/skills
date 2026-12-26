# Execute loop

Per-task dispatch loop for `implement`. The calling `SKILL.md` says where task text comes from; this file owns the loop itself.

Files in this directory: `implementer.md`, `reviewer.md`, `tdd-red-green.md`. Read `shared/subagent-model-size.md` from your skills directory (such as `~/.gemini/antigravity-cli/skills/`, `~/.agents/skills/`, or `~/.claude/skills/`). Paste filled templates only: a subagent gets what you paste and nothing else, so never point it at an issue, a plan file, or chat history.

Before each dispatch, pick a model per `shared/subagent-model-size.md` — smallest capable tier.

## Progress

Two formats, printed in the chat exactly as shown. Printing is never a pause for OK.

**Task list** — whenever the current task changes: before the first dispatch, after each approval, and when Verify is done.

```
Tasks (2/4 done)
✓ 1. <title>
✓ 2. <title> (1 fix)
▸ 3. <title>
· 4. <title>
· Verify
```

`✓` done, `▸` current, `·` waiting. Verify is always the last row and is not counted. Titles never change between prints. Note the number of fixes on a task that needed any.

**Task line** — after every other subagent return, before the next dispatch:

```
Task 3/4 · <title> · implemented → review
Task 3/4 · <title> · rejected (1): <reason in a few words> → fix
Task 3/4 · <title> · fixed (1) → review
```

The number in parentheses counts that task's rejections.

If the harness has a task or to-do view, mirror the list there with the same titles. It does not replace either format: the chat is the record that works everywhere.

## Loop

For each task, in order:

1. Note `BASE_SHA` (`git rev-parse HEAD`)
2. Dispatch implementer subagent — paste `implementer.md` (fill placeholders; absolute path to `tdd-red-green.md`)
3. Note `HEAD_SHA`. Print the task line (`implemented`)
4. Dispatch reviewer subagent — paste `reviewer.md` (fill placeholders; absolute path to `tdd-red-green.md`)
5. If REJECTED → task line (`rejected`) → fix (subagent) → task line (`fixed`) → review again → repeat until APPROVED
6. Once APPROVED, print the task list with the next task, or Verify, as current
7. Only then start Task N+1

## Non-negotiable

Never implement or review in the orchestrator session, no matter who asks. "It's only a few lines" is not an exemption: a change small enough to tempt you into typing it yourself is small enough for a small-tier subagent, and a briefing costing more than the diff is not a reason to skip it.

A green report from the implementer is not review. The reviewer reads the diff.

Do not batch reviews. Task N's review finishes before Task N+1 dispatches.

Every subagent return has its task list or task line in the chat before the next dispatch. "Don't interrupt," a recap at Verify, and the host UI showing the subagent or a to-do view are not exemptions — this is how the user keeps place.
