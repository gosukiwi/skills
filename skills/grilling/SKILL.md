---
name: grilling
description: Grill the user relentlessly about a plan, decision, or idea. Use when the user wants to stress-test their thinking, or uses any 'grill' trigger phrases.
disable-model-invocation: true
---

This skill may run the `explain` skill. Read `shared/delegation.md` from your skills directory (such as `~/.gemini/antigravity-cli/skills/`, `~/.agents/skills/`, `~/.claude/skills/`, or `.agents/skills/`) first, and resolve `explain` the way it describes. Run it in this session, not a subagent.

Interview the user relentlessly until you reach a shared understanding. Map this as a **design tree**: every decision branches into the decisions that hang off it.

Work the tree in **rounds**. The **frontier** is every decision whose prerequisites are already settled: the questions you can ask _now_ without guessing at answers you haven't heard yet. Compute it once per round, then ask its questions **one at a time**, waiting for each answer before the next. A question that depends on another question still open in this round belongs to a _later_ round. An answer can retire or rewrite the questions still waiting in the round: drop or rewrite them rather than ask them as planned. When the round's questions are answered, recompute the frontier and start the next round.

Write each question as a short explanation that ends with your recommendation, then close the message with one bold line, `**Q<n>: <question>**`, so the question is the last thing and stays short. Word it so "yes" accepts it. Follow the `explain` skill.

When the user would have to picture the options to choose between them (how something looks, where it goes), show them instead of describing them; a text sketch in chat is not enough. Write one throwaway HTML file in a temp directory with the options side by side, labelled, and your recommendation marked. Use the app's real colors and fonts if it has them. Open it in the browser, then ask the question in chat as usual. Keep it cheap: static, only the part being decided, no app code touched. If it can't be opened, give the file's full path. A question about how the UI behaves stays as text.

Offer an option on every question that asks you to explain it. If the user picks it, follow `explain` on that question, then ask it again.

Finding _facts_ is your job, never the user's. When a frontier question needs a fact from the environment (filesystem, tools, etc.), dispatch a sub-agent with a fresh context window to find it; don't ask the user for anything you could look up yourself. The _decisions_ are the user's: put each to them and wait.

The session is done when the frontier is empty: every branch of the design tree visited, every fact looked up, nothing left silently assumed. Do not act on it until the user confirms you have reached a shared understanding.
