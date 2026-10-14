"""Per stat behind a hand row: terms that became no grant (skipped saves, guards, working) and unresolved ones."""
import collections, json, pathlib, sys
from idleonwikibot.core.wiki.notes import note_calls
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.repos.version import Version
from idleonwikibot.repos.misc.stat_bonus_repo import StatBonusRepo
from idleonwikibot.core.bonuses.resolve import Resolver, bonus_terms
from idleonwikibot.core.bonuses.terms import Formulas
from idleonwikibot.core.bonuses.places import GUARD_CALLS
from idleonwikibot.facts.misc.stat_formulas import STAT_FORMULAS
from idleonwikibot.facts.misc.screen_formulas import SCREEN_FORMULAS
LIVE = pathlib.Path(".claude/scratch/W55/live")
d = json.load(open(".claude/scratch/W55/survey.json", encoding="utf-8"))
def split(s): return [x.strip() for x in (s or "").split(",") if x.strip()]
liststats = collections.defaultdict(set)
for c in json.loads((LIVE / "calls.json").read_text(encoding="utf-8")):
    calls, _ = note_calls(c["call"], c["call"][2:].split("|")[0].strip())
    if calls: liststats[calls[0].named.get("title") or calls[0].named.get("stat") or ""].update(split(calls[0].named.get("stat")))
repo = Source.for_version(Version("1.22", pathlib.Path(sys.argv[1]))).repo(StatBonusRepo)
rec = repo.fact(STAT_FORMULAS).model_dump(); scr = repo.fact(SCREEN_FORMULAS)
rec["blocks"].update(scr.model_dump()["blocks"]); rec["refused"].update(scr.refused)
F = Formulas.from_record(rec)
sources, working = bonus_terms()
R = Resolver(repo._repositories({o.repository for o in sources} | {o.via_repository for o in sources}), sources, working)
byname = {s.name: s for s in repo.as_list if s.name}
names = {s.id for s in repo.as_list if s.name}
out = []
done = set()
for title in sorted({x["list"] for x in d["hand"]}):
    for s in sorted(liststats[title]):
        rule = byname[s].id
        todo, seen = [rule], set()
        while todo:
            r = todo.pop()
            if r in seen or r in done: continue
            seen.add(r); done.add(r)
            skipped = []
            for t in F.terms(r):
                tgt = F.reference(t)
                if tgt is not None and R.source_of(t) is None:
                    if tgt not in names: todo.append(tgt)
                    continue
                if t.kind == "save" and R.source_of(t) is None: skipped.append("save " + str(t))
                elif t.name in GUARD_CALLS: skipped.append("guard " + str(t))
                elif R.is_working(t): skipped.append("working " + str(t))
            if skipped: out.append(f"[{s}] {r}: " + "; ".join(sorted(set(skipped))))
pathlib.Path(".claude/scratch/W55/skipped.txt").write_text("\n".join(out), encoding="utf-8")
print(len(out))
