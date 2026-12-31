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
- the choices agreed and later dropped, and what changed
- the facts and assumptions behind them

Use only what the reasoning says. If it never gave a reason, write "not stated"; do not make one up. If you spot a gap or a contradiction, show it as one.

If there are no real choices, comparisons, or branching causes in it, skip the page: say so and give a short numbered list in chat.

## Draw it

Describe the graph as JSON and pass it to `scripts/render.py` in this skill's directory. The script does the layout, colors, and legend with Mermaid; don't write HTML or Mermaid yourself.

```bash
python3 <skill-dir>/scripts/render.py <<'JSON'
{
  "title": "Search speed",
  "conclusion": "Search 3 songs at a time and keep the pause.",
  "nodes": [
    {"id": "p", "kind": "problem", "text": "Search is slow", "note": "47 min for 1,000 songs"},
    {"id": "q", "kind": "question", "text": "Keep the pause?"},
    {"id": "yes", "kind": "chosen", "text": "Keep it", "note": "16 min, less risk"},
    {"id": "no", "kind": "rejected", "text": "Remove it", "note": "6 min, but may get blocked"},
    {"id": "a", "kind": "assumption", "text": "The pause lowers the risk", "note": "If wrong, we wait 10 extra minutes for nothing"}
  ],
  "edges": [
    {"from": "p", "to": "q"},
    {"from": "q", "to": "yes"},
    {"from": "q", "to": "no"},
    {"from": "a", "to": "yes", "label": "because we assume"}
  ],
  "details": [{"title": "What it costs", "items": ["A small code change"]}]
}
JSON
```

| Kind | Use for |
|---|---|
| `problem` | What started the reasoning |
| `question` | A decision point; its options branch from it |
| `chosen` | The option that stands at the end |
| `rejected` | An option turned down when it was weighed |
| `reversed` | An option agreed first and dropped later |
| `assumption` | Something a decision was based on but nobody checked |
| `fact` | Something checked or measured, or a cause in a chain |

- **Always a graph, never a table.** Turn a comparison into a question with one branch per option, and put the deciding trade-off in each note.
- **Reversals:** keep the dropped choice and what grew from it. Draw an edge from it to its replacement, labelled with what changed.
- **Assumptions:** draw the edge from the assumption to the decision it supports, labelled "because we assume". Say in the note what happens if it is wrong; if the reasoning doesn't make that clear, say why it is uncertain.
- **Small:** about 12 boxes, 15 at most. Keep `text` to a few words and `note` to one short line. `details` is optional and holds what doesn't fit.
- **Plain words:** no jargon or codes the user hasn't seen.

If the script reports errors, fix the JSON and run it again. It prints the path of the page, which is outside the repo. The page needs internet access to load Mermaid; the content stays on the user's machine.

Open the page in the browser and give its full path. If you can take a screenshot, check that it reads well; if it doesn't, simplify the graph. In chat, add only the conclusion and the weakest assumption, if there is one. Then stop.
