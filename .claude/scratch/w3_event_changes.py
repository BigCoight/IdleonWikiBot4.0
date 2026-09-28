"""Print each event kind where it changes between builds, from editions.json.

Usage: python w3_event_changes.py OUT   (OUT as given to w3_event_editions.py)
"""

from __future__ import annotations

import difflib
import json
import sys
from pathlib import Path

ed = json.loads(Path(sys.argv[1], "editions.json").read_text(encoding="utf-8"))
labels = list(ed)


def changes(title, get):
    print(f"\n## {title}")
    prev = object()
    for lab in labels:
        cur = get(ed[lab])
        if cur != prev:
            print(f"{lab}: {json.dumps(cur)[:1500]}")
        prev = cur


changes("Event_* answers", lambda b: b["events"])
changes("event status (server key and end epoch)", lambda b: b["status"])
changes("event box drop from monsters (gate, roll, item)", lambda b: b["box_drop"])
changes("minigame odds", lambda b: [o[1] for o in b["odds"]])
changes("minigame selector (value, index)", lambda b: b["selector"])
changes("shop lineup literal", lambda b: b["lineup"])
changes(
    "minigame prize chains (EP, other OLA adds, items, condition)",
    lambda b: [(r["event_points"], r["adds"], r["items"], r["condition"]) for r in b["minigame"]],
)
changes("box dispatch (item, trigger, function)", lambda b: sorted(map(tuple, b["dispatch"])))

print("\n## box branches, per trigger")
triggers = sorted({t for b in ed.values() for t in b["boxes"]})
for trig in triggers:
    prev = None
    line = []
    for lab in labels:
        cur = ed[lab]["boxes"].get(trig)
        key = cur["sha1"] if cur else None
        if key != (prev["sha1"] if prev else None):
            if cur is None:
                line.append(f"{lab}: absent")
            elif prev is None:
                line.append(f"{lab}: {cur['function']} draw={cur['draw']} items={cur['items']} families={cur['families']}")
            else:
                sm = difflib.SequenceMatcher(a=prev["literals"], b=cur["literals"], autojunk=False)
                ops = [
                    f"{prev['literals'][i1:i2]}->{cur['literals'][j1:j2]}"
                    for tag, i1, i2, j1, j2 in sm.get_opcodes() if tag != "equal"
                ]
                line.append(f"{lab}: changed ({len(ops)} edits) " + "; ".join(ops)[:1500])
        prev = cur
    print(f"- {trig}")
    for x in line:
        print(f"    {x}")

changes("NinjaInfo[39] (count of values)", lambda b: len(b["shop"]) if b["shop"] else None)
print("\n## NinjaInfo[39] differences")
prev = None
for lab in labels:
    cur = ed[lab]["shop"]
    if prev is not None and cur != prev:
        pairs_p = {prev[i]: prev[i + 1] for i in range(0, len(prev), 2)}
        pairs_c = {cur[i]: cur[i + 1] for i in range(0, len(cur), 2)}
        diff = {k: (pairs_p.get(k), v) for k, v in pairs_c.items() if pairs_p.get(k) != v}
        gone = [k for k in pairs_p if k not in pairs_c]
        print(f"{lab}: {json.dumps(diff)[:2000]} gone={gone}")
    prev = cur
changes("MonsterDrops event tables (keys)", lambda b: sorted(b["drops"]))
print("\n## MonsterDrops event tables, content changes")
prev = None
for lab in labels:
    cur = ed[lab]["drops"]
    if prev is not None:
        for k in sorted(set(cur) | set(prev)):
            if cur.get(k) != prev.get(k):
                print(f"{lab} {k}: {json.dumps(cur.get(k))[:600]}")
    prev = cur
