---
name: diagram
description: Turn a long chain of reasoning into a one-page visual of its decisions, opened in the browser.
argument-hint: "[what to diagram; defaults to the last explanation]"
disable-model-invocation: true
---

Diagram the reasoning the user points at. If they name nothing, use your last message that explained or decided something. If there is none, ask and stop.

Draw the decisions, not the prose. First reduce the reasoning to:

- the conclusion
- each decision that led to it, and what it depended on
- the options rejected, and why
- the facts and assumptions behind them

Use only what the reasoning says. If it never gave a reason, write "not stated"; do not make one up. If you spot a gap or a contradiction, show it as one.

If there are no real choices, comparisons, or branching causes in it, skip the page: say so and give a short numbered list in chat.

## Pick the shape

| Reasoning | Shape |
|---|---|
| Choices that depend on earlier choices | Decision tree |
| Options weighed on the same criteria | Comparison table |
| One thing causes another | Cause-and-effect chain |
| Steps or messages between parts | Flow or sequence diagram |

Use one shape. Add a second only when the reasoning has two separate parts.

## Draw it

Write one static, self-contained HTML file in a temp directory, never in the repo. Use HTML, CSS, and inline SVG: no build step, no libraries, no network requests.

- **Conclusion first:** one plain sentence at the top.
- **Small:** about 9 boxes at most, a few words in each. Group what doesn't fit, and put detail behind a click (`<details>`).
- **Chosen path:** highlighted. Rejected options stay visible but dimmed, each with its reason in a few words.
- **Facts and assumptions:** mark assumptions with a dashed border and the word "assumption". Never rely on color alone, and add a short legend.
- **Plain words:** no jargon or codes the user hasn't seen.
- **Readable:** no overlapping text or lines crossing boxes, in light and dark mode.

Open the file in the browser and give its full path. If you can take a screenshot, check the layout and fix what's broken. In chat, add only the conclusion and the weakest assumption, if there is one. Then stop.
