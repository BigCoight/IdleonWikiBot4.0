"""Hand rows by list, beside each list's stats and their unresolved terms."""
import collections, json, pathlib, re, sys
from idleonwikibot.core.wiki.notes import note_calls
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.repos.version import Version
from idleonwikibot.repos.misc.stat_bonus_repo import StatBonusRepo
LIVE = pathlib.Path(".claude/scratch/W55/live")
d = json.load(open(".claude/scratch/W55/survey.json", encoding="utf-8"))
stats = json.loads((LIVE / "Module_Bonuses_data.json.txt").read_text(encoding="utf-8"))["stats"]
def split(s): return [x.strip() for x in (s or "").split(",") if x.strip()]
liststats = collections.defaultdict(set); listparts = collections.defaultdict(set)
for c in json.loads((LIVE / "calls.json").read_text(encoding="utf-8")):
    calls, _ = note_calls(c["call"], c["call"][2:].split("|")[0].strip())
    if not calls: continue
    n = calls[0].named
    liststats[n.get("title") or n.get("stat") or ""].update(split(n.get("stat")))
    if n.get("part"): listparts[n.get("title") or n.get("stat")].add(n["part"])
repo = Source.for_version(Version("1.22", pathlib.Path(sys.argv[1]))).repo(StatBonusRepo)
byname = {s.name: s for s in repo.as_list if s.name}
def clean(s): return re.sub(r"\[\[[^|\]]*\|([^\]]*)\]\]|\[\[([^\]]*)\]\]", lambda m: m.group(1) or m.group(2), s)
lines = []
for title, rows in sorted(collections.defaultdict(list, {k: [x for x in d["hand"] if x["list"] == k] for k in {x["list"] for x in d["hand"]}}).items()):
    sts = sorted(liststats[title])
    lines.append(f"\n### {title}  stats={sts} part={sorted(listparts[title])}")
    for s in sts:
        one = byname.get(s)
        if one is None: lines.append(f"   [{s}] NOT A STAT IN REPO"); continue
        lines.append(f"   [{s}] rule={one.id} includes={one.includes}")
        for u in one.unresolved: lines.append(f"      unresolved {u.term} ({u.reason})")
    for x in rows:
        lines.append(f"  - {x['key']} | {clean(x['system'])} | {clean(x['text'])[:110]}")
pathlib.Path(".claude/scratch/W55/trace.txt").write_text("\n".join(lines), encoding="utf-8")
print(len(lines))
