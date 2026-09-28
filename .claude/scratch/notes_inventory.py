"""Every note on the W6 notes pages, by subject, table and the column it fills.

A note filling a column other than the table's notes column stands in for a
drawn value; those are the ones to check against the game.

    python .claude/scratch/notes_inventory.py OUT.json
"""

from __future__ import annotations

import collections
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
WIKI = ROOT / "wiki"
#: Columns the editors own: what they write there is the wiki's own.
EDITORS = {"notes", "note"}


def calls(text: str, template: str) -> list[str]:
    out, at = [], 0
    while (start := text.find("{{" + template + "|", at)) >= 0:
        depth, i = 0, start
        while i < len(text):
            if text.startswith("{{", i):
                depth, i = depth + 1, i + 2
            elif text.startswith("}}", i):
                depth, i = depth - 1, i + 2
                if depth == 0:
                    break
            else:
                i += 1
        out.append(text[start + 2 + len(template) + 1 : i - 2])
        at = i
    return out


def split(body: str) -> list[str]:
    parts, depth, start = [], 0, 0
    i = 0
    while i < len(body):
        pair = body[i : i + 2]
        if pair in ("{{", "[["):
            depth, i = depth + 1, i + 2
            continue
        if pair in ("}}", "]]"):
            depth, i = depth - 1, i + 2
            continue
        if body[i] == "|" and depth == 0:
            parts.append(body[start:i])
            start = i + 1
        i += 1
    parts.append(body[start:])
    return parts


def main() -> None:
    report: dict[str, dict] = {}
    for page in sorted(WIKI.glob("Data_*_Notes.wiki")):
        text = page.read_text(encoding="utf-8")
        found = []
        for template in ("TableNote", "TasksNote"):
            for body in calls(text, template):
                parts = split(body)
                positional = [p for p in parts if "=" not in p.split("[[")[0].split("{{")[0]]
                named = {p.split("=", 1)[0].strip(): p.split("=", 1)[1] for p in parts if p not in positional}
                table = positional[0] if positional else ""
                row = positional[1] if len(positional) > 1 else ""
                if table == "table":
                    continue  # the page's own usage line
                for column, value in named.items():
                    found.append({"table": table, "row": row, "column": column, "value": value})
        counts = collections.Counter((one["table"], one["column"]) for one in found)
        report[page.stem] = {
            "notes": len(found),
            "standing_in": sum(1 for one in found if one["column"] not in EDITORS),
            "by_column": {f"{t}.{c}": n for (t, c), n in sorted(counts.items())},
            "examples": {
                f"{t}.{c}": next(one["value"][:140] for one in found if (one["table"], one["column"]) == (t, c))
                for (t, c) in sorted(counts)
                if c not in EDITORS
            },
        }
    pathlib.Path(sys.argv[1]).write_text(json.dumps(report, indent=1, ensure_ascii=False), encoding="utf-8")
    for name, one in report.items():
        print(f"{name:34} notes {one['notes']:4}  standing in for drawn cells {one['standing_in']:4}")


if __name__ == "__main__":
    main()
