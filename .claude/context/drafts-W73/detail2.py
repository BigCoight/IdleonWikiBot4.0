import json
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.repos.version import Version
from idleonwikibot.repos.misc.stat_bonus_repo import StatBonusRepo
from idleonwikibot.subjects.bonuses import Bonuses
s = Source.for_version(Version("1.23"))
n = json.loads(Bonuses(s, "1.23").page().text)
for name in ("Apocalypse Wow (Bonus 1)", "Apocalypse Wow (Golden Food Bonus)", "Royal Turban", "Royal Turban (Stats)"):
    print(name, [k for k, v in n["stats"].items() if name in v.get("bonuses", []) or any(name in g.get("bonuses", []) for g in v.get("groups", []))])
for k, st in s.repo(StatBonusRepo).items():
    for g in st.grants:
        if g.name in ("Apocalypse Wow", "Royal Turban"):
            print(k, g.repository, g.key, g.slot, g.term)
