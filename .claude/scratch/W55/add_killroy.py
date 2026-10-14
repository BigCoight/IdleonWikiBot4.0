"""Killroy's Skull Shop bonuses: a curve on the model, a term source and a system."""
import pathlib


def edit(path: str, old: str, new: str) -> None:
    p = pathlib.Path(path)
    t = p.read_text(encoding="utf-8")
    assert t.count(old) == 1, (path, old[:60])
    p.write_text(t.replace(old, new), encoding="utf-8")


edit("idleonwikibot/models/misc/killroy_skull_shop_offer.py",
     '''from idleonwikibot.models.base import Model
''', '''from idleonwikibot.models.base import Model
from idleonwikibot.models.common.level_curve import LevelCurve
''')
edit("idleonwikibot/models/misc/killroy_skull_shop_offer.py",
     '''    #: ``base + gain``, which the bonus approaches and never reaches.
    cap: Numeric
''', '''    #: ``base + gain``, which the bonus approaches and never reaches.
    cap: Numeric
    #: The rule as a curve over the purchases: ``decay``, ``base + gain · L /
    #: (half + L)``.
    bonus_curve: LevelCurve | None = None
''')
edit("idleonwikibot/repos/misc/killroy_skull_shop_repo.py",
     '''        cap=base + gain,
        mark=mark,''', '''        cap=base + gain,
        bonus_curve=LevelCurve.decayed(gain, half, base),
        mark=mark,''')
p = pathlib.Path("idleonwikibot/repos/misc/killroy_skull_shop_repo.py")
t = p.read_text(encoding="utf-8")
if "import LevelCurve" not in t:
    anchor = "from idleonwikibot.models.misc.killroy_skull_shop_offer import"
    assert t.count(anchor) == 1
    t = t.replace(anchor, "from idleonwikibot.models.common.level_curve import LevelCurve\n" + anchor)
    p.write_text(t, encoding="utf-8")

edit("idleonwikibot/overrides/names/bonus_terms.toml", '''[[source]]
call = "RandomEvent"
dispatch = "FractalIslandBonus"''', '''[[source]]
call = "RandomEvent"
dispatch = "KillroyBonuses"
key = 1
repository = "KillroySkullShopRepo"
match = "bonus.index"
text = "description"
evidence = "RandomEvent(\\"KillroyBonuses\\", t) is base + gain * L / (half + L), L the purchases in OptionsListAccount[228 + t] (467 + t - 3 from t = 3); the Skull Shop offer whose bonus index is t sells them (t = 0: Artifact Find Chance, OptionsListAccount[228])."

[[source]]
call = "RandomEvent"
dispatch = "FractalIslandBonus"''')

edit("idleonwikibot/overrides/wiki/bonus_systems.toml", '''[[system]]
repository = "ClamworksPromotionRepo"''', '''[[system]]
repository = "KillroySkullShopRepo"
system = "Skull Shop"
page = "Killroy"
name = "Skull Shop"
curve = "bonus.bonusCurve"
counter = "purchase"
family = "World 2"

[[system]]
repository = "ClamworksPromotionRepo"''')
