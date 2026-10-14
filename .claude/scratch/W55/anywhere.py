"""For each hand row: every rule (named or not) whose grants carry a matching name, and every data list drawing it."""
import json, pathlib, re, sys, collections
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.repos.version import Version
from idleonwikibot.repos.misc.stat_bonus_repo import StatBonusRepo
d = json.load(open(".claude/scratch/W55/survey.json", encoding="utf-8"))
stats = json.loads(pathlib.Path(".claude/scratch/W55/live/Module_Bonuses_data.json.txt").read_text(encoding="utf-8"))["stats"]
repo = Source.for_version(Version("1.22", pathlib.Path(sys.argv[1]))).repo(StatBonusRepo)
def norm(s): return re.sub(r"[^a-z0-9]", "", s.lower())
grants = collections.defaultdict(set)
for s in repo.as_list:
    for g in s.grants: grants[norm(g.name)].add(f"{s.id}{'('+s.name+')' if s.name else ''}<{g.term}>")
lists = collections.defaultdict(set)
for s, v in stats.items():
    for b in v["bonuses"]: lists[norm(re.sub(r" \(.*\)$", "", b))].add(s)
out = []
for x in d["hand"]:
    k = norm(re.sub(r" \(\d\)$|\(Bonus \d\)", "", x["key"]))
    hit = sorted(grants.get(k, ()))
    out.append(f"{x['list']} | {x['key']} || lists: {sorted(lists.get(k, ()))[:6]} || rules: {hit[:4]}")
pathlib.Path(".claude/scratch/W55/anywhere.txt").write_text("\n".join(out), encoding="utf-8")
