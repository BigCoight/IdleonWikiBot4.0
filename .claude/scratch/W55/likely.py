"""For each hand row not drawn by name: the list's own rows sharing a word with its name, system or text."""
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
STOP = {"from", "with", "each", "your", "this", "that", "level", "bonus", "gain", "chance", "more", "skill", "talent", "shop", "purchase", "upgrade", "upgrades"}
def words(s): return {w for w in re.findall(r"[a-z]{4,}", re.sub(r"\[\[[^|\]]*\|", "", s.lower())) if w not in STOP}
for x in d["hand"]:
    stats = liststats[x["list"]]
    if not stats: continue
    want = words(x["key"]) | words(x["system"])
    hits = []
    for s in stats:
        for n in p["stats"].get(s, {}).get("bonuses", []):
            b = p["bonuses"][n]
            got = words(n) | words(str(b.get("system", "")))
            if want & got: hits.append(f"{n} [{b.get('system')}]")
    print(f"{x['list']} | {x['key']} | {re.sub(r'.*[|]', '', x['system'])[:30]} => {sorted(set(hits))[:5]}")
