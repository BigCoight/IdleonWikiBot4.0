"""Read-only: classified.json as one line per T.draw call, for review."""
from __future__ import annotations

import json
import sys
from pathlib import Path

HERE = Path(__file__).parent
AGREED = {"amount", "exact", "chance", "text", "text+perLevel", "picture", "link", "area", "item",
          "coins", "perLevel", "costs", "notes", "field", "name"}


def status(c: dict) -> str:
    labels = [col["label"].removeprefix("spread of ") for col in c["columns"]]
    if not labels or any(l.startswith(("UNCOVERED", "UNREAD")) or l.startswith("list of") for l in labels):
        return "C"
    if all(l in AGREED for l in labels):
        return "A"
    return "B"


def main() -> None:
    calls = json.load(open(HERE / "classified.json", encoding="utf-8"))
    only = sys.argv[1] if len(sys.argv) > 1 else None
    for c in calls:
        if only and c["module"] != only:
            continue
        c["status"] = status(c)
        opts = ",".join(k for k in c["options"] if k not in ("name", "caption", "notes"))
        cols = "; ".join(f"{col['id']}={col['label']}" for col in c["columns"])
        print(f"{c['status']} {c['module']}.{c['function'].removeprefix('p.')}[{c['name']}] L{c['line']} "
              f"opts({opts}) rows({','.join(c['rowkeys'])}) :: {cols}")
    json.dump(calls, open(HERE / "classified.json", "w", encoding="utf-8"), indent=1)


if __name__ == "__main__":
    main()
