#!/usr/bin/env python3
"""Render a decision graph (JSON on stdin or a file) as a standalone HTML page."""
import argparse
import html
import json
from pathlib import Path
import re
import sys
import tempfile

MERMAID = "https://cdn.jsdelivr.net/npm/mermaid@13.0.0/dist/mermaid.min.js"
MERMAID_SRI = "sha384-TxQHtmX41zT7+Usuq2Lc2q3Scx8O5jnvSSzQp9Gc4i6ikEsihcZ8gi3eLehP3b5F"
MAX_NODES = 15

# kind -> (tag shown in the box, legend text)
KINDS = {
    "problem": ("Problem", None),
    "question": ("", None),
    "chosen": ("✓ Chosen", "✓ Chosen"),
    "rejected": ("✕ Rejected", "✕ Rejected"),
    "reversed": ("↺ Agreed, then dropped", "↺ Agreed, then dropped"),
    "assumption": ("? Assumed, not checked", "? Assumed, not checked"),
    "fact": ("Fact", None),
}

PAGE = """<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>@TITLE@</title>
<style>
:root{color-scheme:light dark;--bg:#f7f7f5;--card:#fff;--fg:#1d2126;--mut:#59616b;--line:#a9b0b9;--ok:#0b6b4f;--okbg:#e0f3eb;--warn:#8a5200;--warnbg:#fdf1dc}
@media(prefers-color-scheme:dark){:root{--bg:#15181c;--card:#22272d;--fg:#eceef0;--mut:#a7b0ba;--line:#5a646f;--ok:#6fd3ae;--okbg:#17332a;--warn:#f0b75e;--warnbg:#33280f}}
body{margin:0;padding:28px 24px;background:var(--bg);color:var(--fg);font:16px/1.45 system-ui,sans-serif}
h1{font-size:24px;line-height:1.3;max-width:34em;margin:0 auto 16px;text-align:center}
.legend{display:flex;flex-wrap:wrap;justify-content:center;gap:8px;font-size:13px;margin-bottom:20px}
.legend span{border:1px solid var(--line);border-radius:6px;padding:2px 10px}
.legend .chosen{border:2px solid var(--ok);background:var(--okbg)}
.legend .rejected{color:var(--mut)}
.legend .reversed{border-color:var(--warn);background:var(--warnbg)}
.legend .assumption{border:2px dashed var(--mut)}
#graph{overflow-x:auto;--mermaid-mainBkg:var(--card);--mermaid-nodeBorder:var(--line);--mermaid-nodeTextColor:var(--fg);--mermaid-lineColor:var(--mut);--mermaid-background:var(--bg);--mermaid-edgeLabelBackground:var(--bg);--mermaid-flowchartEdgeLabelColor:var(--mut)}
#graph svg{display:block;margin:auto;max-width:100%;height:auto}
#graph .node text{fill:var(--fg)}
#graph .node text tspan:not([font-weight]){fill:var(--mut)}
#graph .node:not(.question) text tspan:first-child{font-size:12.5px;letter-spacing:.02em}
#graph .node:not(.question) rect{rx:10px}
#graph .chosen text tspan:first-child{fill:var(--ok)}
#graph .reversed text tspan:first-child{fill:var(--warn)}
#graph .question rect{stroke:var(--mut)}
#graph .edge-thickness-thick path{stroke:var(--ok);stroke-width:2.5px}
#graph .edge-thickness-thick .marker{fill:var(--ok);stroke:none}
#graph .chosen rect{fill:var(--okbg);stroke:var(--ok);stroke-width:2.5px}
#graph .rejected rect{fill:var(--bg)}
#graph .rejected text{fill:var(--mut)}
#graph .reversed rect{fill:var(--warnbg);stroke:var(--warn)}
#graph .assumption rect{stroke:var(--mut);stroke-width:2px;stroke-dasharray:6 4}
#graph .edgeLabel rect{stroke:none}
details{max-width:46em;margin:16px auto 0}summary{cursor:pointer;font-weight:600}
</style></head><body>
<h1>@CONCLUSION@</h1>
<div class="legend">@LEGEND@</div>
<div id="graph"><p>The diagram needs internet access to load Mermaid. In text:</p>@FALLBACK@</div>
@DETAILS@
<script src="@MERMAID@" integrity="@SRI@" crossorigin="anonymous"></script>
<script>
if (window.mermaid) {
  // Not system-ui: Firefox measures it narrower than it draws it, so text overflows the boxes.
  mermaid.initialize({startOnLoad: false, securityLevel: 'strict', theme: 'base',
    themeVariables: {fontFamily: 'Arial, sans-serif', fontSize: '15px'},
    flowchart: {htmlLabels: true, useMaxWidth: false, wrappingWidth: 230, nodeSpacing: 32, rankSpacing: 48, padding: 14}});
  mermaid.render('decision-graph', @SOURCE@)
    .then(r => {
      const graph = document.getElementById('graph');
      graph.innerHTML = r.svg;
      // Shrink wide graphs to fit, but scroll before the text gets too small.
      const svg = graph.querySelector('svg');
      svg.style.minWidth = svg.viewBox.baseVal.width * 0.7 + 'px';
    })
    .catch(e => console.error(e));
}
</script></body></html>
"""


def clean(text):
    return " ".join(str(text).split())


def escape(text):
    """Encode punctuation so Mermaid never reads it as syntax or Markdown."""
    return re.sub(r"[!-/:-@\[-`{-~]", lambda m: f"#{ord(m[0])};", clean(text))


def validate(data):
    if not isinstance(data, dict):
        return ["the input must be a JSON object"]
    errors = [f"missing '{k}'" for k in ("conclusion", "nodes", "edges") if not data.get(k)]
    if errors:
        return errors
    ids = [n.get("id") for n in data["nodes"]]
    if len(ids) != len(set(ids)):
        errors.append("node ids must be unique")
    if len(ids) > MAX_NODES:
        errors.append(f"{len(ids)} nodes; the limit is {MAX_NODES}. Group some or move them to 'details'")
    for n in data["nodes"]:
        if not n.get("id") or not n.get("text"):
            errors.append(f"node needs 'id' and 'text': {n}")
        if n.get("kind") not in KINDS:
            errors.append(f"node '{n.get('id')}': kind must be one of {', '.join(KINDS)}")
    kinds = {n.get("id"): n.get("kind") for n in data["nodes"]}
    linked = set()
    for e in data["edges"]:
        for end in ("from", "to"):
            if e.get(end) not in ids:
                errors.append(f"edge {end} unknown node '{e.get(end)}'")
            linked.add(e.get(end))
        if kinds.get(e.get("to")) == "assumption":
            errors.append(f"edge to assumption '{e['to']}': point it the other way, from the assumption to the decision it supports")
    errors += [f"node '{i}' is not connected to anything" for i in ids if i not in linked]
    return errors


def note_for(node):
    if node["kind"] in ("rejected", "reversed") and not node.get("note"):
        return "Reason not stated"
    return node.get("note", "")


def to_mermaid(data):
    names = {n["id"]: f"n{i}" for i, n in enumerate(data["nodes"])}
    kinds = {n["id"]: n["kind"] for n in data["nodes"]}
    lines = ["flowchart TB"]
    for n in data["nodes"]:
        tag, note = KINDS[n["kind"]][0], note_for(n)
        label = "<br/>".join(filter(None, [
            tag, f"<b>{escape(n['text'])}</b>", escape(note) if note else ""]))
        left, right = ("([", "])") if n["kind"] == "question" else ("(", ")")
        lines.append(f'{names[n["id"]]}{left}"{label}"{right}')
        lines.append(f'class {names[n["id"]]} {n["kind"]}')
    for e in data["edges"]:
        arrow = {"chosen": "==>", "rejected": "-.->"}.get(kinds[e["to"]], "-->")
        if arrow == "==>" and kinds[e["from"]] in ("assumption", "reversed"):
            arrow = "-->"  # thick arrows trace only the winning path
        label = f'|"{escape(e["label"])}"|' if e.get("label") else ""
        lines.append(f'{names[e["from"]]} {arrow}{label} {names[e["to"]]}')
    return "\n".join(lines)


def to_html(data):
    esc = lambda t: html.escape(clean(t))
    used = {n["kind"] for n in data["nodes"]}
    items = "".join(
        f"<li>{esc(': '.join(filter(None, [KINDS[n['kind']][0], n['text'], note_for(n)])))}</li>"
        for n in data["nodes"])
    details = "".join(
        f"<details><summary>{esc(d['title'])}</summary><ul>"
        + "".join(f"<li>{esc(i)}</li>" for i in d["items"]) + "</ul></details>"
        for d in data.get("details", []))
    values = {
        "TITLE": esc(data.get("title") or data["conclusion"]),
        "CONCLUSION": esc(data["conclusion"]),
        "LEGEND": "".join(f'<span class="{k}">{v[1]}</span>' for k, v in KINDS.items() if v[1] and k in used),
        "FALLBACK": f"<ol>{items}</ol>",
        "DETAILS": details,
        "MERMAID": MERMAID,
        "SRI": MERMAID_SRI,
        "SOURCE": json.dumps(to_mermaid(data)).replace("</", "<\\/"),
    }
    return re.sub(r"@([A-Z]+)@", lambda m: values[m[1]], PAGE)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", nargs="?", default="-", help="JSON file, or - for stdin")
    parser.add_argument("--out", help="HTML path (default: a new temp directory)")
    args = parser.parse_args()
    try:
        raw = sys.stdin.read() if args.input == "-" else Path(args.input).read_text(encoding="utf-8")
        data = json.loads(raw)
    except (OSError, ValueError) as error:
        sys.exit(f"error: {error}")
    errors = validate(data)
    if errors:
        sys.exit("\n".join(f"error: {e}" for e in errors))
    out = Path(args.out) if args.out else Path(tempfile.mkdtemp(prefix="diagram-")) / "diagram.html"
    out.write_text(to_html(data), encoding="utf-8")
    print(out.resolve())


if __name__ == "__main__":
    main()
