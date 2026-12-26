# Execute loop

Per-task dispatch loop for `implement`. The calling `SKILL.md` says where task text comes from; this file owns the loop itself.

Files in this directory: `implementer.md`, `reviewer.md`, `tdd-red-green.md`. Read `shared/subagent-model-size.md` from your skills directory (such as `~/.gemini/antigravity-cli/skills/`, `~/.agents/skills/`, or `~/.claude/skills/`). Paste filled templates only: a subagent gets what you paste and nothing else, so never point it at an issue, a plan file, or chat history.

Before each dispatch, pick a model per `shared/subagent-model-size.md` — smallest capable tier.

## Progress

Two formats, printed in the chat exactly as shown. Never a pause for OK.

**Task list** — before the first dispatch, after each approval, and when Verify is done.

```
Tasks (2/4 done)
✓ 1. <title>
✓ 2. <title> (1 fix)
▸ 3. <title>
· 4. <title>
· Verify
```

`✓` done, `▸` current, `·` waiting. Verify is always last and not counted. Titles never change.

**Task line** — after every other subagent return. `(n)` is the rejection round.

```
Task 3/4 · <title> · implemented → review
Task 3/4 · <title> · rejected (1): <reason in a few words> → fix
Task 3/4 · <title> · fixed (1) → review
```

If the harness has a to-do view, mirror the list there and still print both.

## Loop

Print the task list with task 1 as current. Then, for each task, in order:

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

Never dispatch before printing: the task list before the first dispatch, then the last return's task list or line. A prose summary of the tasks, "don't interrupt," a recap at Verify, and the host UI or a to-do view showing progress are not exemptions.
