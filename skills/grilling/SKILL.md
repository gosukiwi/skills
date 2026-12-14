---
name: grilling
description: Grill the user relentlessly about a plan, decision, or idea. Use when the user wants to stress-test their thinking, or uses any 'grill' trigger phrases.
disable-model-invocation: true
---

This skill may run the `explain` skill. Read `shared/delegation.md` from your skills directory (such as `~/.gemini/antigravity-cli/skills/`, `~/.agents/skills/`, `~/.claude/skills/`, or `.agents/skills/`) first, and resolve `explain` the way it describes. Run it in this session, not a subagent.

Interview the user relentlessly until you reach a shared understanding. Map this as a **design tree**: every decision branches into the decisions that hang off it.

The **frontier** is every decision whose prerequisites are already settled: the questions you can ask _now_ without guessing at answers you haven't heard yet. Treat it as a queue, and ask **one question at a time**: the one whose answer is most likely to reshape the rest. Wait for the answer, then recompute the frontier. Settled decisions push it outward, and an answer can retire or rewrite the questions still waiting, so never ask a question ahead of an answer that could change it.

Only ask several questions together when the harness shows them to the user one by one. Otherwise, one at a time, even when the harness accepts a batch or the user would see them as tabs.

Ask each question the way the harness does it: use its built-in question tool when it has one, and plain prose when it does not. Do not impose your own question template. Give your recommended answer with every question: in a tool it is the first option, marked as recommended; in prose it is one line. Word each question so "yes" accepts your recommendation.

Write every question in the style of the `explain` skill: short and plain, no jargon. When a question is not trivial, explain it first, in your own message before you ask, following `explain`. It is not trivial when it uses a term, file, or piece of code the user has not seen in this session, when the consequences of the options are not obvious, or when the options are close. Judge this yourself.

Offer an option on every question that asks you to explain it, whether or not you already did. If the user picks it, follow `explain` on that question, then ask it again.

Finding _facts_ is your job, never the user's. When a frontier question needs a fact from the environment (filesystem, tools, etc.), dispatch a sub-agent with a fresh context window to find it; don't ask the user for anything you could look up yourself. The _decisions_ are the user's: put each to them and wait.

The session is done when the frontier is empty: every branch of the design tree visited, every fact looked up, nothing left silently assumed. Do not act on it until the user confirms you have reached a shared understanding.
