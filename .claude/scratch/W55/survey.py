"""Read-only survey: bonus-list hand rows by list and system, and `?` stacks by stat and term."""
import collections, json, pathlib, re, sys
from idleonwikibot.core.wiki.notes import note_calls
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.repos.version import Version
from idleonwikibot.repos.misc.stat_bonus_repo import StatBonusRepo
from idleonwikibot.core.bonuses.stacking import term_stacking
from idleonwikibot.core.bonuses.terms import Formulas, rule_code
from idleonwikibot.facts.misc.stat_formulas import STAT_FORMULAS
from idleonwikibot.facts.misc.screen_formulas import SCREEN_FORMULAS
LIVE = pathlib.Path(".claude/scratch/W55/live")
data = json.loads((LIVE / "Module_Bonuses_data.json.txt").read_text(encoding="utf-8"))
stats = data["stats"]
def split(s): return [x.strip() for x in (s or "").split(",") if x.strip()]
# list title -> what it draws, per notes page
lists = collections.defaultdict(dict)
for c in json.loads((LIVE / "calls.json").read_text(encoding="utf-8")):
    calls, _ = note_calls(c["call"], c["call"][2:].split("|")[0].strip())
    if not calls: continue
    n = calls[0].named
    title = n.get("title") or n.get("stat") or ""
    page = n.get("notes") or ("Data:" + c["page"].split("/")[0] + " Notes")
    drawn = set(split(n.get("bonuses")))
    for s in split(n.get("stat")): drawn |= set(stats.get(s, {}).get("bonuses", []))
    lists[page].setdefault(title, set()).update(drawn)
hand, overrides, orphans = [], 0, []
for f, page in [("Data_Skilling_Bonus_Notes", "Data:Skilling Bonus Notes"), ("Data_3D_Printer_Notes", "Data:3D Printer Notes"),
                ("Data_Coins_Notes", "Data:Coins Notes"), ("Data_Crystal_Monster_Notes", "Data:Crystal Monster Notes")]:
    calls, problems = note_calls((LIVE / f"{f}.txt").read_text(encoding="utf-8"))
    for one in calls:
        title, key = (one.args + ("", ""))[:2]
        if title not in lists[page]:
            orphans.append((page, title, key)); continue
        if key in lists[page][title]: overrides += 1; continue
        hand.append({"page": page, "list": title, "key": key, "system": one.named.get("system", ""),
                     "name": one.named.get("name", ""), "text": one.named.get("text", ""), "line": one.line})
print("system= calls:", {p: sum(1 for x in hand if x["page"] == p) for p in lists if any(x["page"] == p for x in hand)},
      "overrides:", overrides, "orphans:", len(orphans))
def sysname(s): return re.sub(r"\[\[[^|\]]*\|([^\]]*)\]\]|\[\[([^\]]*)\]\]", lambda m: m.group(1) or m.group(2), s)
by_sys = collections.Counter(sysname(x["system"]) for x in hand)
print("hand rows", len(hand), "distinct bonuses", len({(x["page"], x["key"]) for x in hand}))
for s, n in by_sys.most_common(): print(f"  {n:3} {s}")
# ? pairs
q = {s: [b for b, st in zip(v["bonuses"], v.get("stacks", [])) if "?" in st.split()] for s, v in stats.items()}
q = {s: v for s, v in q.items() if v}
print("? pairs", sum(map(len, q.values())), "stats", len(q))
src = Source.for_version(Version("1.22", pathlib.Path(sys.argv[1])))
repo = src.repo(StatBonusRepo)
rec = repo.fact(STAT_FORMULAS).model_dump(); scr = repo.fact(SCREEN_FORMULAS)
rec["blocks"].update(scr.model_dump()["blocks"]); rec["refused"].update(scr.refused)
F = Formulas.from_record(rec)
codes = {}
def code_of(rule, term):
    if rule not in codes:
        codes[rule] = {str(t): ways for t, ways in term_stacking(rule_code(F.rules[rule])).items()}
    return sorted({w.code for w in codes[rule].get(term, set()) if w.kind == "unclassified"})
terms = collections.defaultdict(lambda: collections.defaultdict(set))
for st in repo.as_list:
    if st.name not in q: continue
    for g in st.grants:
        if g.where or "unclassified" not in (g.stacks or ["unclassified"]): continue
        terms[st.name][(g.via or st.id, g.term, tuple(code_of(g.via or st.id, g.term)))].add(g.name)
out = {"hand": hand, "orphans": orphans, "q": q,
       "terms": {s: [{"rule": r, "term": t, "code": list(c), "grants": sorted(n)} for (r, t, c), n in v.items()] for s, v in terms.items()}}
(pathlib.Path(".claude/scratch/W55/survey.json")).write_text(json.dumps(out, indent=1), encoding="utf-8")
codestr = collections.Counter()
for s, v in out["terms"].items():
    for one in v: codestr[(one["code"][0] if one["code"] else "(none)")[:90]] += len(one["grants"])
print("distinct ? terms", sum(map(len, out["terms"].values())))
for c, n in codestr.most_common(40): print(f"  {n:3} {c}")
