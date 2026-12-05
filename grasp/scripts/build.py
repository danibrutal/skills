#!/usr/bin/env python3
"""Validate an grasp data file and render the drill page.

Usage: python3 build.py <data.json> <output.html>

Exits non-zero with a list of problems if the data does not match the schema
described in references/writing-guide.md. Fix the data and run again.
"""
import json
import sys
from pathlib import Path

TEMPLATE = Path(__file__).resolve().parent.parent / "assets" / "template.html"
PLACEHOLDER = "/*__DATA__*/"


def check(d):
    p = []

    def need(obj, key, typ, where):
        if not isinstance(obj, dict) or key not in obj:
            p.append(f"{where}: missing '{key}'")
            return None
        if not isinstance(obj[key], typ):
            p.append(f"{where}.{key}: expected {typ.__name__ if isinstance(typ, type) else typ}")
            return None
        return obj[key]

    need(d, "title", str, "root")
    need(d, "range", str, "root")

    files = need(d, "files", list, "root") or []
    if not files:
        p.append("files: at least one file is required")
    for i, f in enumerate(files):
        need(f, "path", str, f"files[{i}]")
        need(f, "add", int, f"files[{i}]")
        need(f, "del", int, f"files[{i}]")

    concepts = d.get("concepts") or []
    if not isinstance(concepts, list) or len(concepts) > 4:
        p.append("concepts: list of 0-4 items")
    else:
        for i, c in enumerate(concepts):
            need(c, "name", str, f"concepts[{i}]")
            need(c, "def", str, f"concepts[{i}]")

    flow = d.get("flow")
    if flow is not None:
        for side in ("before", "after"):
            nodes = need(flow, side, list, "flow") or []
            if not 1 <= len(nodes) <= 8:
                p.append(f"flow.{side}: 1-8 nodes")
            for i, n in enumerate(nodes):
                need(n, "t", str, f"flow.{side}[{i}]")
                if n.get("k", "") not in ("", "new", "risky", "removed"):
                    p.append(f"flow.{side}[{i}].k: one of '', new, risky, removed")

    st = d.get("stakeholder")
    if st is not None:
        mode = need(st, "mode", str, "stakeholder")
        if mode == "pick":
            opts = need(st, "options", list, "stakeholder") or []
            if not 3 <= len(opts) <= 4:
                p.append("stakeholder.options: 3-4 options")
            if sum(1 for o in opts if isinstance(o, dict) and o.get("correct") is True) != 1:
                p.append("stakeholder.options: exactly one option needs correct: true")
            for i, o in enumerate(opts):
                for k in ("name", "role", "why"):
                    need(o, k, str, f"stakeholder.options[{i}]")
            story = need(st, "story", dict, "stakeholder") or {}
            for k in ("as", "text", "source"):
                need(story, k, str, "stakeholder.story")
        elif mode != "ask":
            p.append("stakeholder.mode: 'pick' or 'ask' (or set stakeholder to null to skip the step)")

    hunks = need(d, "hunks", list, "root") or []
    if not 1 <= len(hunks) <= 6:
        p.append("hunks: 1-6 hunks")
    for i, h in enumerate(hunks):
        need(h, "file", str, f"hunks[{i}]")
        need(h, "line", int, f"hunks[{i}]")
        for k in ("what", "why", "breaks"):
            need(h, k, str, f"hunks[{i}]")
        lines = need(h, "lines", list, f"hunks[{i}]") or []
        if not lines or len(lines) > 20:
            p.append(f"hunks[{i}].lines: 1-20 lines (trim the hunk)")
        for j, l in enumerate(lines):
            if not isinstance(l, str) or not l or l[0] not in "+- ":
                p.append(f"hunks[{i}].lines[{j}]: must start with '+', '-' or a space")

    quiz = need(d, "quiz", list, "root") or []
    if not 2 <= len(quiz) <= 4:
        p.append("quiz: 2-4 questions")
    answers = []
    for i, q in enumerate(quiz):
        need(q, "q", str, f"quiz[{i}]")
        need(q, "why", str, f"quiz[{i}]")
        need(q, "topic", str, f"quiz[{i}]")
        opts = need(q, "options", list, f"quiz[{i}]") or []
        if not 3 <= len(opts) <= 4:
            p.append(f"quiz[{i}].options: 3-4 options")
        a = need(q, "answer", int, f"quiz[{i}]")
        if a is not None and not 0 <= a < len(opts):
            p.append(f"quiz[{i}].answer: index out of range")
        answers.append(a)
        hk = q.get("hunk")
        if hk is not None and (not isinstance(hk, int) or not 0 <= hk < len(hunks)):
            p.append(f"quiz[{i}].hunk: index of a hunk, or null")
    if len(quiz) >= 3 and len(set(answers)) == 1:
        p.append("quiz: every correct answer sits at the same position; shuffle them")

    keys = need(d, "keyChanges", list, "root") or []
    if not 2 <= len(keys) <= 4:
        p.append("keyChanges: 2-4 items")

    nc = d.get("notCovered", [])
    if not isinstance(nc, list):
        p.append("notCovered: list of strings")
    return p


def main():
    if len(sys.argv) != 3:
        print(__doc__)
        sys.exit(2)
    data = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    problems = check(data)
    if problems:
        print("Data does not match the schema:")
        for x in problems:
            print("  -", x)
        sys.exit(1)
    payload = json.dumps(data, ensure_ascii=False).replace("</", "<\\/").replace("<!--", "\\u003c!--")
    html = TEMPLATE.read_text(encoding="utf-8")
    if PLACEHOLDER not in html:
        print("Template is missing the data placeholder")
        sys.exit(1)
    out = Path(sys.argv[2])
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html.replace(PLACEHOLDER, payload, 1), encoding="utf-8")
    print(out.resolve())


if __name__ == "__main__":
    main()
