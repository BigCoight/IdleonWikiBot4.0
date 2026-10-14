"""Every formula rule, named or not, and how many grants it has."""
import pathlib, sys
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.repos.version import Version
from idleonwikibot.repos.misc.stat_bonus_repo import StatBonusRepo, stat_names
from idleonwikibot.facts.misc.stat_formulas import STAT_FORMULAS
from idleonwikibot.facts.misc.screen_formulas import SCREEN_FORMULAS
repo = Source.for_version(Version("1.22", pathlib.Path(sys.argv[1]))).repo(StatBonusRepo)
rec = repo.fact(STAT_FORMULAS); scr = repo.fact(SCREEN_FORMULAS)
names = stat_names()
allrules = sorted(set(rec.model_dump()["blocks"]) | set(scr.model_dump()["blocks"]))
blocks = {**rec.model_dump()["blocks"], **scr.model_dump()["blocks"]}
print("blocks", len(blocks), "stats in repo", len(repo.as_list), "named", sum(1 for s in repo.as_list if s.name))
for b, v in blocks.items():
    rules = v if isinstance(v, dict) else {}
    print(b, type(v).__name__, list(rules)[:200] if isinstance(v, dict) else str(v)[:100])
