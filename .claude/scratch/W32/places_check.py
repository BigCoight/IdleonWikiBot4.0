"""Each named stat's places on 1.22, with what counts there; sends nothing."""
from collections import Counter

from idleonwikibot.repos.base import Loader
from idleonwikibot.repos.misc.stat_bonus_repo import StatBonusRepo
from idleonwikibot.repos.version import Version

version = Version("1.22")
repo = Loader.for_version(version).get(StatBonusRepo)
stats = repo.as_list
print("stats", len(stats), "grants", sum(len(one.grants) for one in stats))
for stat in stats:
    if not stat.name or not stat.places:
        continue
    print(f"{stat.name} ({stat.id}): main {sum(not g.where for g in stat.grants)} grants, includes {stat.includes}")
    for place in stat.places:
        here = [g for g in stat.grants if g.where == place.id]
        print(f"    {place.id} name={place.name!r} replaces={place.replaces} fixed={place.fixed} "
              f"includes={place.includes} grants={len(here)} {Counter(g.repository for g in here).most_common(3)}")
targets = Counter((s.name or s.id, g.target) for s in stats for g in s.grants if g.target)
print("targets on named stats:", {k: v for k, v in targets.items() if k[0] and not k[0].count(".")})
