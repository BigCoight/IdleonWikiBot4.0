import json
from idleonwikibot.core.wiki.client import Wiki, DEFAULT_API
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.repos.version import Version
from idleonwikibot.subjects.bonuses import Bonuses
from idleonwikibot.subjects.farming import Farming
from idleonwikibot.subjects.caverns.page import Caverns
w = Wiki(DEFAULT_API); s = Source.for_version(Version("1.23"))
def load(cls):
    p = cls(s, "1.23").page(); return json.loads(p.text), json.loads(w.read(p.title))
n, l = load(Bonuses)
for part in ("stats", "bonuses"):
    a, b = l[part], n[part]
    print(part, "added", sorted(set(b) - set(a))[:20], "removed", sorted(set(a) - set(b))[:20],
          "changed", [k for k in a if k in b and a[k] != b[k]][:20])
n, l = load(Farming)
a, b = l["_tables"]["max_levels"]["values"], n["_tables"]["max_levels"]["values"]
print("farming values: added", sorted(set(b) - set(a)), "changed", [k for k in a if a[k] != b.get(k)])
for k in a:
    if a[k] != b.get(k):
        for x, y in zip(a[k]["sources"], b[k]["sources"]):
            if x != y: print("  ", k, x, "\n   ->", y)
n, l = load(Caverns)
for name in ("Bravery",):
    ra = {r["monument"] if "monument" in r else i: r for i, r in enumerate(l["_tables"]["monuments"]["rows"])}
for row_l, row_n in zip(l["_tables"]["monuments"]["rows"], n["_tables"]["monuments"]["rows"]):
    for x, y in zip(row_l["rewards"], row_n["rewards"]):
        if x != y: print("  monument", {k: (x.get(k), y.get(k)) for k in set(x) | set(y) if x.get(k) != y.get(k)})
    if len(row_l["rewards"]) != len(row_n["rewards"]): print("  monument rewards count", len(row_l["rewards"]), len(row_n["rewards"]))
print("=== detail")
n, l = load(Bonuses)
for k in ("AGI", "Defence"):
    a, b = l["stats"][k], n["stats"][k]
    for f in set(a) | set(b):
        if a.get(f) != b.get(f): print(k, f, json.dumps(a.get(f))[:300], "\n  ->", json.dumps(b.get(f))[:300])
for k in ("Royal Turban", "Royal Turban (Stats)", "Apocalypse Wow", "Apocalypse Wow (Bonus 1)", "Apocalypse Wow (Golden Food Bonus)"):
    print(k, json.dumps(l["bonuses"].get(k))[:250], "\n  NEW", json.dumps(n["bonuses"].get(k))[:250])
for q in ("Apocalypse Wow", "Royal Turban"):
    got = w._call({"action": "query", "format": "json", "list": "search", "srsearch": f'insource:"{q}"', "srlimit": "50", "srwhat": "text"})
    print(q, [x["title"] for x in got["query"]["search"]])
