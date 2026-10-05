"""Read-only: survey.json's cells sorted against the agreed column kinds.

Each cell gets one label: an agreed kind, a pair of kinds (a composite the
declaration has to say), or `UNCOVERED:<what>`. Each call gets the table-level
needs that are not column kinds. Writes classified.json and prints counts."""
from __future__ import annotations

import collections
import json
import re
from pathlib import Path

HERE = Path(__file__).parent
STRUCT = {"format", "calc", "list", "html"}


def label(col: dict) -> str:
    f = set(col["features"])
    exprs = " ".join(col["exprs"])
    if not col["exprs"]:
        return "UNREAD"
    if "cargo" in f:
        return "UNCOVERED:cargo query"
    if "expand" in f:
        return "UNCOVERED:template expansion"
    if re.search(r"given\s*\(\s*note", exprs) and not (f - STRUCT - {"picture"}):
        return "notes"
    core = f - STRUCT
    order = ["costs", "perLevel", "chance", "coins", "bits", "item", "area", "amount", "exact",
             "picture", "text", "name", "link", "tooltip", "template", "parserfn"]
    present = [k for k in order if k in core]
    if "costs" in present:
        present = [k for k in present if k not in ("perLevel", "amount")]
    if "text" in present and "perLevel" in present:
        present = ["text+perLevel"] + [k for k in present if k not in ("text", "perLevel")]
    if not present:
        bare = all(re.fullmatch(r"[\w.\[\]'\" ]+(?:\s+or\s+'[^']*')?", e.strip()) for e in col["exprs"])
        return "field" if bare else "UNCOVERED:lua logic"
    if "bits" in present:
        return "UNCOVERED:bits" if len(present) == 1 else "UNCOVERED:bits+" + "+".join(p for p in present if p != "bits")
    if "template" in present:
        names = sorted(set(re.findall(r"\{\{([A-Z][\w ]*)", exprs)))
        return "UNCOVERED:template " + ",".join(names or ["?"])
    lab = "+".join(present)
    if "list" in f and len(present) >= 1 and re.search(r"table\.concat|\bfor\b", exprs):
        lab = "list of " + lab
    return lab


TABLE_NEEDS = {
    "perRow": "entries side by side (perRow)",
    "head": "no heading row (head=false)",
    "across": "cards N across (across)",
    "wide": "wide pictures (wide)",
    "attrs": "table attributes (attrs)",
    "style": "table style",
    "title": "title column named",
    "form": "form fixed",
}
ROW_NEEDS = {
    "raw": "group heading rows (raw)",
    "line": "row highlight (line)",
    "attrs": "cell anchors (attrs)",
    "maxLevel": "level box max (maxLevel)",
    "minLevel": "level box min",
    "counter": "counted box (counter)",
    "placeholder": "box placeholder",
    "digits": "box digits",
}


def main() -> None:
    calls = json.load(open(HERE / "survey.json", encoding="utf-8"))
    kinds: collections.Counter = collections.Counter()
    for c in calls:
        for col in c["columns"]:
            col["label"] = label(col)
            if col.get("spread"):
                col["label"] = "spread of " + col["label"]
            kinds[col["label"]] += 1
            col_extra = set(col.get("extra", [])) - {"head"}
            col["colopts"] = sorted(col_extra)
        needs = [TABLE_NEEDS[k] for k in c["options"] if k in TABLE_NEEDS]
        needs += [ROW_NEEDS[k] for k in c["rowkeys"] if k in ROW_NEEDS]
        mf = set(c["module_features"])
        if "cargo" in mf:
            needs.append("cargo query")
        src = " ".join(e for col in c["columns"] for e in col["exprs"])
        if "templateCells" in src:
            needs.append("editors' row template (templateCells)")
        c["needs"] = needs
        c["uncovered"] = sorted({col["label"] for col in c["columns"] if "UNCOVERED" in col["label"] or "UNREAD" in col["label"]})
    json.dump(calls, open(HERE / "classified.json", "w", encoding="utf-8"), indent=1)
    for k, n in kinds.most_common():
        print(f"{n:4d}  {k}")


if __name__ == "__main__":
    main()
