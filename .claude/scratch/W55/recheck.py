"""Each hand row against the payload this branch builds: drawn in its list now, drawn elsewhere, or not."""
import collections, json, pathlib, re
from idleonwikibot.core.wiki.notes import note_calls
LIVE = pathlib.Path(".claude/scratch/W55/live")
d = json.load(open(".claude/scratch/W55/survey.json", encoding="utf-8"))
p = json.load(open(".claude/scratch/W55/payload.json", encoding="utf-8"))
def split(s): return [x.strip() for x in (s or "").split(",") if x.strip()]
liststats = collections.defaultdict(set)
for c in json.loads((LIVE / "calls.json").read_text(encoding="utf-8")):
    calls, _ = note_calls(c["call"], c["call"][2:].split("|")[0].strip())
    if calls: liststats[calls[0].named.get("title") or calls[0].named.get("stat") or ""].update(split(calls[0].named.get("stat")))
def norm(s): return re.sub(r"[^a-z0-9]", "", re.sub(r"\(.*?\)", "", s.lower()))
where = collections.defaultdict(set)
for s, v in p["stats"].items():
    for n in v["bonuses"]: where[norm(n)].add(s)
out = collections.defaultdict(list)
for x in d["hand"]:
    k = norm(x["key"]); stats = liststats[x["list"]]
    here = sorted(where.get(k, set()) & stats); elsewhere = sorted(where.get(k, set()) - stats)
    tag = "IN LIST" if here else ("ELSEWHERE" if elsewhere else "NOT DRAWN")
    out[tag].append(f"{x['list']} | {x['key']} | {', '.join(here or elsewhere)[:90]}")
for tag, rows in out.items():
    print(f"## {tag} {len(rows)}"); [print("  ", r) for r in rows]
