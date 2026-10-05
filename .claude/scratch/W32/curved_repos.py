"""Batch C: curves a repository sets from another table (a rule's constant, a
fill repository). Models gain the fields; repositories the dependency and a
step after their rows are made. Prints what changed."""
import pathlib, re, sys

ROOT = pathlib.Path(__file__).parents[3] / "idleonwikibot"
IMPORT = "from idleonwikibot.models.common.level_curve import BonusCurved, LevelCurve\n"


def edit(relative: str, pairs: list[tuple[str, str]]) -> None:
    path = ROOT / relative
    text = path.read_text(encoding="utf-8")
    for old, new in pairs:
        if text.count(old) != 1:
            sys.exit(f"{relative}: expected one of:\n{old}")
        text = text.replace(old, new, 1)
    path.write_text(text, encoding="utf-8")
    print("edited", relative)


def add_import(relative: str, line: str, after: str = "from idleonwikibot.models.base import") -> None:
    path = ROOT / relative
    text = path.read_text(encoding="utf-8")
    if line in text:
        return
    m = re.search(re.escape(after) + r"[^\n]*\n", text)
    if m is None:
        m = re.search(r"from __future__ import annotations\n\n", text)
    text = text[: m.end()] + line + text[m.end():]
    path.write_text(text, encoding="utf-8")


DOLLAR = '''
    #: What the screen fills the text's ``$`` with at each level, where it
    #: computes it from the level (its fill repository); None where it reads
    #: the player's state or writes no ``$``.
    dollar_curve: LevelCurve | None = None
'''

# --- models -----------------------------------------------------------------
edit("models/misc/compass_upgrade.py", [("class CompassUpgrade(Model):", "class CompassUpgrade(BonusCurved):")])
add_import("models/misc/compass_upgrade.py", IMPORT)
for relative, cls in (("models/misc/compass_upgrade.py", "CompassUpgrade"), ("models/world7/legend_talent.py", "LegendTalent"),
                      ("models/world7/sushi.py", "SushiStationUpgrade")):
    path = ROOT / relative
    text = path.read_text(encoding="utf-8")
    start = text.index(f"class {cls}(")
    nxt = text.find("\nclass ", start + 1)
    body = text[start: nxt if nxt != -1 else len(text)]
    # before the first method or Meta of the class, else at its end
    anchor = re.search(r"\n    (def |class Meta)", body)
    at = start + (anchor.start() if anchor else len(body.rstrip("\n")))
    text = text[:at] + DOLLAR.rstrip("\n") + "\n" + text[at:]
    path.write_text(text, encoding="utf-8")
    print("dollar_curve", cls)

edit("models/world6/sneaking_item.py", [("class SneakingGemstone(SneakingItem):", "class SneakingGemstone(SneakingItem, BonusCurved):")])
add_import("models/world6/sneaking_item.py", IMPORT)
edit("models/world5/gaming_palette.py", [("class GamingPalette(Model):", "class GamingPalette(BonusCurved):")])
add_import("models/world5/gaming_palette.py", IMPORT)

# --- repositories -------------------------------------------------------------
edit("repos/world6/sneaking_item_repo.py", [
    ('''    sections = ("NjEQ",)
    category = "Worlds/6"
''', '''    sections = ("NjEQ",)
    category = "Worlds/6"

    rules: SneakingRulesRepo
'''),
    ('''            self.add(str(key), item)
''', '''            self.add(str(key), item)
        self._gem_curves()

    def _gem_curves(self) -> None:
        """Each gemstone's ``base + scale × n ÷ (half + n)`` for ``n`` collected
        (``Ninja("GemstoneBonus")``), its half from the sneaking rules."""
        rules = self.rules.by_key.get(SNEAKING_RULES)
        if rules is None:
            return
        for one in self.as_list:
            if isinstance(one, SneakingGemstone):
                one.bonus_curve = LevelCurve.decayed(one.scale, float(rules.gem_half), one.base_value)
'''),
])
add_import("repos/world6/sneaking_item_repo.py",
           "from idleonwikibot.models.common.level_curve import LevelCurve\n"
           "from idleonwikibot.repos.world6.sneaking_rules_repo import ONLY as SNEAKING_RULES\n"
           "from idleonwikibot.repos.world6.sneaking_rules_repo import SneakingRulesRepo\n",
           after="from idleonwikibot.repos.base import")
edit("repos/world5/gaming_palette_repo.py", [
    ('''    sections = ("GamingPalette",)
    category = "Worlds/5"
''', '''    sections = ("GamingPalette",)
    category = "Worlds/5"

    rule: GamingPaletteRuleRepo
'''),
    ('''            self.add(str(row.name), row)
''', '''            self.add(str(row.name), row)
        found = self.rule.by_key.get(PALETTE_RULE)
        for one in self.as_list:
            # The colour's value a level, or `value × level ÷ (decay_half + level)`
            # for a decay colour (`GamingStatType("PaletteBonus")`).
            if found is not None and int(one.uses_decay):
                one.bonus_curve = LevelCurve.decayed(one.bonus_value, float(found.decay_half))
            else:
                one.bonus_curve = LevelCurve.per_level(one.bonus_value)
'''),
])
add_import("repos/world5/gaming_palette_repo.py",
           "from idleonwikibot.models.common.level_curve import LevelCurve\n"
           "from idleonwikibot.repos.world5.gaming_palette_rule_repo import ONLY as PALETTE_RULE\n"
           "from idleonwikibot.repos.world5.gaming_palette_rule_repo import GamingPaletteRuleRepo\n",
           after="from idleonwikibot.repos.base import")

FILL_STEP = '''
    def _fills(self) -> None:
        """Each row's curves from {what}, joined by its place among the keyed rows."""
        held = {{{key}: one for one in self.{dep}.as_list}}
        for at, one in enumerate(self.by_key.values()):
            found = held.get({row_key})
            if found is None:
                continue
{body}
'''
FILLS = [
    ("repos/misc/compass_upgrade_repo.py", "CompassUpgradeFillRepo", "fills", "repos.misc.compass_upgrade_fill_repo",
     '''            self.add(str(upgrade.name), upgrade)
''', "int(one.index)", "at", "the compass screen's fills",
     '''            one.bonus_curve = found.bonus or one.bonus_curve
            one.dollar_curve = found.dollar'''),
    ("repos/world7/legend_talent_repo.py", "LegendTalentFillRepo", "fills", "repos.world7.legend_talent_fill_repo",
     '''            self.add(str(row.name), row)
''', "int(one.index)", "at", "the Legend Talents screen's fills",
     '''            one.dollar_curve = found.curve'''),
    ("repos/world7/minehead_upgrade_repo.py", "MineheadUpgradeFillRepo", "fills", "repos.world7.minehead_upgrade_fill_repo",
     '''            self.add(str(upgrade.name), upgrade)
''', "int(one.row)", "at", "the Minehead screen's fills",
     '''            one.dollar_curve = found.curve'''),
    ("repos/world7/sushi_station_upgrade_repo.py", "SushiUpgradeFillsRepo", "fills", "repos.world7.sushi_upgrade_fills_repo",
     '''            self.add(str(upgrade.name), upgrade)
''', "int(one.row)", "at", "the Sushi Station screen's fills",
     '''            one.dollar_curve = found.curve'''),
]
for relative, dep_cls, dep, module, last_add, key, row_key, what, body in FILLS:
    path = ROOT / relative
    text = path.read_text(encoding="utf-8")
    if text.count(last_add) != 1:
        sys.exit(f"{relative}: add line not unique")
    text = text.replace(last_add, last_add + "        self._fills()\n", 1)
    text = re.sub(r'(\n    category = "[^"]+"\n)', r"\1\n    " + dep + ": " + dep_cls + "\n", text, count=1)
    text = text.rstrip("\n") + "\n" + FILL_STEP.format(what=what, key=key, dep=dep, row_key=row_key, body=body)
    path.write_text(text, encoding="utf-8")
    add_import(relative, f"from idleonwikibot.{module} import {dep_cls}\n", after="from idleonwikibot.repos.base import")
    print("fills", relative)
