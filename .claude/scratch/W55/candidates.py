"""Grants and unresolved terms of the rules that could give a stat to a list with none."""
import pathlib, sys
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.repos.version import Version
from idleonwikibot.repos.misc.stat_bonus_repo import StatBonusRepo
repo = Source.for_version(Version("1.22", pathlib.Path(sys.argv[1]))).repo(StatBonusRepo)
by = {s.id: s for s in repo.as_list}
for rule in sys.argv[2:]:
    s = by.get(rule)
    if s is None: print(f"\n{rule}: NOT A STAT (fewer than one source term, or no rule)"); continue
    print(f"\n{rule} name={s.name} includes={s.includes}")
    print("   grants:", sorted({f"{g.name} [{g.term}]" for g in s.grants})[:40])
    print("   unresolved:", [f"{u.term} ({u.reason})" for u in s.unresolved])
