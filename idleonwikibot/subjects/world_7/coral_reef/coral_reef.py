"""``Module:CoralReef/data.json``: the Coral Reef, Coral Kid and Dancing Coral.

- **Fish** (`CoralReefFishRepo`, `MapNameRepo`): each reef fish, the POW it
  needs (a mantissa and a power of ten in the game) and the map its cage is on.
- **Coral Kid** (`CoralKidUpgradeRepo`, `CoralRulesFacts`): each upgrade's text,
  and from the game's code its cost, cost growth, bonus curve and unlock; the
  Singularity Mode upgrades (from ``kid_singularity_from``, paid in Singularity
  Spirals) in ``singularity``, numbered from 1 as its screen shows them.
- **Transmute** (``singularity`` values, ``singularity_rules``): the Singularity
  Spirals a Transmute gives, as a calculator formula of the page's Divinity PTS,
  active kills, hours of Time Elapsed and the level of the upgrade that raises
  its base (the bonus flow's ``MenagerieStuff.CK_BaseValue``).
- **Dancing Coral** (`DancingCoralUpgradeRepo`, `CoralRulesFacts`): each coral's cost,
  bonus text, amount per level, the shrine it raises and by how many levels,
  and the shrine level its bonus counts from.
- **Corals** (`CoralReefUpgradeRepo`, `CoralReefFillFacts`): each reef coral's text,
  most levels, base cost and cost growth (a level costs ``base * growth^level``,
  ``ReefCost``), each mark's amount per level where the screen fills it so, and
  ``fills``: each mark as a curve of the coral's level, the coral's own share
  where another system adds to it.
  The game's placeholders (``Orange...``) are left out. Pillar Coral's levels
  unlock Sneaking upgrades (`SneakingUpgradeRepo`'s ``coral_level_required``);
  Anemone Coral's add the Tome Epilogue's bonuses in order (`TomeEpilogueBonusRepo`).

The fish, Coral Kid and Dancing Coral tables are declared; the corals, each
with its level list folded inside its bonus, stay drawn by ``Module:CoralReef``,
which reads ``corals``, published beside the declared tables.
"""

from __future__ import annotations

import re
from typing import Any

from idleonwikibot.core.wiki.animation_files import wiki_file_of
from idleonwikibot.core.wiki.asset_files import asset_file
from idleonwikibot.core.wiki.cost_formula import check, folded, geometric
from idleonwikibot.core.wiki.curves import PerLevel, curve, fitted_curve
from idleonwikibot.core.wiki.max_levels import max_level
from idleonwikibot.core.wiki.numbers import figure
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Subject, Table, needs
from idleonwikibot.core.wiki.upgrade_caps import cap_column
from idleonwikibot.facts.plumbing.rules.game_math import GAME_MATH
from idleonwikibot.facts.world_7.coral_reef.coral_kid.singularity_rules import (
    SINGULARITY_RULES,
)
from idleonwikibot.facts.world_7.luminous_menagerie.menagerie_max_levels import (
    CORAL_RULE,
)
from idleonwikibot.models._core.types import spaced
from idleonwikibot.models.world_7.coral_reef.coral_rules import CoralRules
from idleonwikibot.overrides.constants import pending
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.rule_text import level_formula
from idleonwikibot.repos.account.pets.companion_repo import CompanionRepo
from idleonwikibot.repos.general.maps.map_name_repo import MapNameRepo
from idleonwikibot.repos.plumbing.bonus_index.stat_bonus_repo import StatBonusRepo
from idleonwikibot.repos.world_4.tome_epilogue.tome_epilogue_bonus_repo import (
    TomeEpilogueBonusRepo,
)
from idleonwikibot.repos.world_6.sneaking.sneaking_upgrade_repo import SneakingUpgradeRepo
from idleonwikibot.repos.world_7.coral_reef.coral_kid.coral_kid_swap_facts import (
    CoralKidSwapFacts,
)
from idleonwikibot.repos.world_7.coral_reef.coral_kid.coral_kid_upgrade_repo import (
    CoralKidUpgradeRepo,
)
from idleonwikibot.repos.world_7.coral_reef.coral_reef_fill_facts import (
    CoralReefFillFacts,
)
from idleonwikibot.repos.world_7.coral_reef.coral_reef_fish_repo import CoralReefFishRepo
from idleonwikibot.repos.world_7.coral_reef.coral_reef_upgrade_repo import (
    CoralReefUpgradeRepo,
)
from idleonwikibot.repos.world_7.coral_reef.coral_rules_facts import CoralRulesFacts
from idleonwikibot.repos.world_7.coral_reef.dancing_coral.dancing_coral_upgrade_repo import (
    DancingCoralUpgradeRepo,
)
from idleonwikibot.repos.world_7.luminous_menagerie.luminous_menagerie_rules import (
    MenagerieRules,
)
from idleonwikibot.repos.world_7.luminous_menagerie.menagerie_max_levels_facts import (
    MenagerieMaxLevelsFacts,
)
from idleonwikibot.views.picture_index import row_names

#: The corals whose levels unlock a list of their own: Anemone Coral's adds the
#: Tome Epilogue's bonuses, Pillar Coral's Sneaking's upgrades.
ANEMONE = pending(2)
PILLAR = pending(3)

#: A coral the game has not written yet: one word and an ellipsis (``Orange...``).
PLACEHOLDER = re.compile(r"^\w+\.\.\.$")


def _kid_curve(bonus: Any) -> PerLevel | None:
    """A Coral Kid bonus as a curve: so much per level, or ``most * level / (half + level)``."""
    if bonus.kind == "linear" and bonus.per is not None:
        return curve("add", per=bonus.per)
    if bonus.most is not None and bonus.half is not None:
        return curve("decay", x1=bonus.most, x2=bonus.half)
    return None


def kid_rules(rules: CoralRules | None, index: int) -> dict[str, Any]:
    """A Coral Kid upgrade's cost, cost growth, bonus curve and unlock, from the game's code."""
    if rules is None or index >= len(rules.kid_bonuses):
        return {}
    first = index == 0
    return {
        "cost": (rules.kid_cost_bases[index] if rules.kid_cost_bases
                 else rules.kid_base * rules.kid_position_growth**index),
        "costGrowth": rules.kid_level_growth[index],
        "bonus": rules.kid_bonuses[index].model_dump(exclude_none=True),
        "curve": _kid_curve(rules.kid_bonuses[index]),
        "unlockLevel": None if first else rules.kid_unlock_levels[index],
        "unlockCost": rules.kid_first_cost if first else None,
        "unlockChance": rules.kid_first_chance if first else None,
    }


def _with_cost(row: dict[str, Any]) -> dict[str, Any]:
    """A Coral Kid upgrade with ``costFormula``, ``cost × growth^L`` (the game's
    ``CoralKidUpgCost``), where its cost is known."""
    if row.get("cost") is not None and row.get("costGrowth") is not None:
        row["costFormula"] = geometric(float(row["cost"]), float(row["costGrowth"]))
    return row


def _corals(source: Source) -> list[dict[str, Any]]:
    fills = source.repo(CoralReefFillFacts).as_list
    unlocks = source.repo(MenagerieRules).only(MenagerieMaxLevelsFacts)
    raised = unlocks.rules.get(CORAL_RULE) if unlocks is not None else None
    out = []
    for at, one in enumerate(source.repo(CoralReefUpgradeRepo).as_list):
        text = spaced(one.desc)
        if PLACEHOLDER.match(text):
            continue
        row: dict[str, Any] = {
            "index": at, "text": text,
            # The coral a Menagerie unlock raises: its max level with the unlock, its own kept.
            **({"maxLevel": max_level(source, CORAL_RULE)["most"], "ownMaxLevel": one.max_level}
               if raised is not None and raised.row == at else {"maxLevel": one.max_level}),
            "costBase": one.cost_base, "costGrowth": one.cost_scaling,
            "costFormula": geometric(float(one.cost_base), float(one.cost_scaling)),
            "perLevel": {fill.mark: fill.per_level for fill in fills if fill.coral == at and fill.per_level},
            "fills": {fill.mark: drawn for fill in fills
                      if fill.coral == at and (drawn := fitted_curve(fill.curve)) is not None},
        }
        if at == PILLAR:
            pillar = [u for u in source.repo(SneakingUpgradeRepo).as_list if u.coral_level_required]
            row["levels"] = [{"level": u.coral_level_required, "upgrade": spaced(u.name)}
                             for u in sorted(pillar, key=lambda u: u.coral_level_required or 0)]
        if at == ANEMONE:
            bonuses = source.repo(TomeEpilogueBonusRepo).as_list[: int(one.max_level)]
            row["levels"] = [{"level": n + 1, "bonus": str(b.bonus)} for n, b in enumerate(bonuses)]
        out.append(row)
    return out


def _fish(source: Source) -> list[dict[str, Any]]:
    """The reef's fish by the POW they need, the least first (the game lists them by position)."""
    maps = source.repo(MapNameRepo).as_list
    return sorted(
        ({"index": one.index, "pow": one.pow_mantissa * 10 ** one.pow_exponent, "mapId": one.map_id,
          "place": spaced(maps[int(one.map_id)].name) if int(one.map_id) < len(maps) else None}
         for _key, one in source.repo(CoralReefFishRepo).items()),
        key=lambda fish: fish["pow"],
    )


def _kid(source: Source) -> list[dict[str, Any]]:
    rules = source.repo(CoralRulesFacts).row()
    return [
        _with_cost({"index": one.index, "text": spaced(one.description), **kid_rules(rules, one.index),
                    **_swapped(source, one.index, str(one.description))})
        for _key, one in source.repo(CoralKidUpgradeRepo).items()
    ]


def _swapped(source: Source, index: int, text: str) -> dict[str, Any]:
    """The text the screen shows an owner of a companion instead (`CoralKidSwapFacts`), and the companion."""
    swap = source.repo(CoralKidSwapFacts).by_key.get(str(index))
    companions = source.repo(CompanionRepo).as_list
    if swap is None or not 0 <= swap.companion < len(companions):
        return {}
    # The screen swaps the game's text with its underscores; the description reads with spaces.
    phrase, replacement = swap.phrase.replace("_", " "), swap.replacement.replace("_", " ")
    if phrase not in text:
        return {}
    owner = companions[swap.companion]
    return {"withCompanion": spaced(owner.display_name or owner.id),
            "textWithCompanion": spaced(text.replace(phrase, replacement))}


def _dancing(source: Source) -> list[dict[str, Any]]:
    rules = source.repo(CoralRulesFacts).row()
    return [
        {"index": one.index, "cost": one.cost, "text": spaced(one.bonus),
         "perLevel": one.bonus_per_level, "curve": curve("add", per=one.bonus_per_level),
         "shrine": spaced(one.shrine),
         "currency": (spaced(rules.dancing_currencies[one.index])
                      if rules and one.index < len(rules.dancing_currencies) else None),
         "shrineLevels": rules.shrine_levels if rules else None,
         "bonusFrom": rules.bonus_from if rules else None}
        for _key, one in source.repo(DancingCoralUpgradeRepo).items()
    ]


#: Fish i is drawn by the game as its Fishie<i> animation, as the export writes it.
FISH_SPIN = "Scenery/Sprites/Scenery3/Fishie{}.gif"
#: Each coral's name on the wiki, by its place: the game draws corals only as pictures and names none.
#: What the Transmute reads, as the page's calculator fields: Divinity PTS, the active kills and the
#: hours of Time Elapsed it counts; and the field for the level of the upgrade raising its base.
TRANSMUTE_READS = {"Divinity[24]": "divinityPts", "OptionsListAccount[623]": "activeKills",
                   "OptionsListAccount[624]": "timeElapsed"}
TRANSMUTE_LEVEL = "transmuteLevel"
#: The bonus flow's rule for the Transmute's base, which names the upgrade raising it.
TRANSMUTE_BASE = "MenagerieStuff.CK_BaseValue"
#: The item a Singularity Mode upgrade is paid in (``CoralKidUpgCost`` from ``kid_singularity_from`` on).
SPIRAL = "CKsing"

#: The corals' names, the wiki's (the game names none), as the bonus lists name them.
CORAL_NAMES = dict(enumerate(row_names("CoralReefUpgradeRepo")))


def coral_file(at: int) -> str:
    """A coral's picture: the wiki file holding the game's ``ReefA<n>`` sprite, else the wiki's own
    art under the coral's name (Brain, Anemone, Pillar and Paragorgia are drawn so on 1.23)."""
    return asset_file(f"assets/data/ReefA{at}.png") or (f"{CORAL_NAMES[at]}.png" if at in CORAL_NAMES else "")


def _without_saved(text: str) -> str:
    """The game's text without the player's running totals.

    Left out: a "Total Bonus: ..." tail, and a line that reports the player's
    own figures, which the game writes as an aside in brackets ("(Your Divinity
    LV of $ boosts ...)") or with `^`. A `$` anywhere else is the upgrade's own
    value ("you only get $% as many hours"), so it becomes the per-level fill
    `{` and the line stays.
    """
    kept = []
    for line in text.split("@"):
        line = re.sub(r"\s*Total Bonus:.*$", "", line, flags=re.S)
        if "^" in line or re.match(r"\s*\(.*\$", line):
            continue
        kept.append(line.replace("$", "{"))
    return "@".join(kept)


class CoralReef(Subject):
    """The reef's fish, Coral Kid's upgrades and the Dancing Corals; the corals stay drawn by the module."""

    place = Place("Coral Reef")

    # A coral's name is the wiki's (the game draws corals only as pictures): a
    # note's coralName on the fish table.
    fish = Table("fish_rows", key="index", files={"image_file": "{fish_picture}", "coral_file": "{coral_picture}"})
    # A note's `after` is a line under the game's text.
    kid = Table("kid_rows", key="number")
    singularity = Table("singularity_rows", key="number", values="transmute_values")
    dancing = Table("dancing_rows", key="number")
    corals = Table("coral_list", key="index", notes=False, files={"file": "{coral_picture}"})
    max_levels = Table("_no_rows", key="key", notes=False, values="max_level_values")

    def _no_rows(self) -> list[dict[str, Any]]:
        return []

    def max_level_values(self) -> dict[str, Any]:
        """What raises a coral's max level past its own (:mod:`core.wiki.max_levels`), where a build has it."""
        unlocks = self.source.repo(MenagerieRules).only(MenagerieMaxLevelsFacts)
        if unlocks is None or CORAL_RULE not in unlocks.rules:
            # A build before the Menagerie raises nothing: the entry is there, empty.
            return {"coral": None}
        held = max_level(self.source, CORAL_RULE)
        named = CORAL_NAMES.get(held["row"], f"Coral {held['row'] + 1}")
        return {"coral": {**held, "appliesTo": [named]}}

    def fish_rows(self) -> list[dict[str, Any]]:
        return _fish(self.source)

    def fish_picture(self, one: dict[str, Any]) -> str:
        """The wiki file the manifest uploads the fish's animation as."""
        return wiki_file_of(FISH_SPIN.format(int(one["index"]))) or ""

    def coral_picture(self, one: dict[str, Any]) -> str:
        return coral_file(int(one["index"]))

    def _singularity_from(self) -> int | None:
        rules = self.source.repo(CoralRulesFacts).row()
        return None if rules is None else rules.kid_singularity_from

    def kid_rows(self) -> list[dict[str, Any]]:
        """The Divinity upgrades: every upgrade before Singularity Mode's."""
        first = self._singularity_from()
        return [one for one in self._kid_rows() if first is None or one["number"] <= first]

    def singularity_rows(self) -> list[dict[str, Any]]:
        """The Singularity Mode upgrades, numbered from 1, their cost in Singularity Spirals."""
        first = self._singularity_from()
        if first is None:
            return []
        spiral = self.source.item_name(SPIRAL)
        return [{**one, "number": one["number"] - first, "cost_unit": spiral}
                for one in self._kid_rows() if one["number"] > first]

    def transmute_values(self) -> dict[str, Any]:
        """The Transmute's Singularity Spirals as a formula of the page's fields (``formula``,
        floored as a Transmute gives them), and the Singularity upgrade whose level is the fourth
        (``raisedBy``); None before Singularity Mode."""
        kid = self.source.repo(CoralKidUpgradeRepo)
        rules, first = kid.rules(SINGULARITY_RULES), self._singularity_from()
        if rules is None or first is None:
            return {"transmute": None}
        helpers = needs(kid.rules(GAME_MATH), "the game_math_rules code fact")
        stat = needs(self.source.repo(StatBonusRepo).get(TRANSMUTE_BASE), "the Transmute's base in the bonus flow")
        grant = stat.grants[0]
        coral = needs(self.source.repo(CoralRulesFacts).row(), "the coral_rules code fact")
        per = needs(coral.kid_bonuses[int(grant.key)].per, "the Transmute base upgrade's amount a level")
        raised = grant.term.replace("'", '"').replace(", ", ",")

        def written(key: str, terms: dict[str, str | float]) -> str:
            rule = rules[key]
            return level_formula(rule.expression, terms, rule.inputs, (0, 0), helpers=helpers)

        parts = {name: f"({written(name, {**TRANSMUTE_READS, raised: f'({per} * {TRANSMUTE_LEVEL})'})})"
                 for name in ("CK_BaseValue", "CK_KillMulti", "CK_TimeMulti")}
        total = written("CK_TotalValue", {f'MenagerieStuff("{name}",0,0)': part for name, part in parts.items()})
        # Each part as the box shows it beside the total: the base, the kills' and the hours' multipliers.
        shown = {name: check(folded(part)) for name, part in parts.items()}
        return {"transmute": {"formula": check(folded(f"floor({total})")), "raisedBy": int(grant.key) - first + 1,
                              "base": shown["CK_BaseValue"], "killMulti": shown["CK_KillMulti"],
                              "timeMulti": shown["CK_TimeMulti"]}}

    def _kid_rows(self) -> list[dict[str, Any]]:
        out = []
        for one in _kid(self.source):
            unlock = "cost" if one.get("unlockCost") else "level" if one.get("unlockLevel") else None
            chance = one.get("unlockChance")
            out.append({
                "number": one["index"] + 1, "effect_text": _without_saved(one["text"]), "curve": one.get("curve"),
                "unlock_kind": unlock, "unlock_cost": one.get("unlockCost"), "unlock_level": one.get("unlockLevel"),
                "unlock_after": (f" Divinity PTS ({figure(100 * chance)}% chance)"
                                 if unlock == "cost" and chance is not None else None),
                "cost": one.get("cost"), "cost_growth": one.get("costGrowth"), "cost_formula": one.get("costFormula"),
                **cap_column(self.source, CoralKidUpgradeRepo, one["index"]),
                "withCompanion": one.get("withCompanion"),
                "textWithCompanion": _without_saved(one["textWithCompanion"]) if one.get("textWithCompanion") else None,
            })
        return out

    def dancing_rows(self) -> list[dict[str, Any]]:
        out = []
        for one in _dancing(self.source):
            raised = one["shrineLevels"]
            out.append({
                "number": one["index"] + 1, "currency": one["currency"], "cost": one["cost"],
                "text": one["text"], "curve": one["curve"],
                "first_line": f"+{figure(raised)} Max LV for {one['shrine']}" if raised else one["shrine"],
                "bonus_after": (f" per {one['shrine']} LV above Lv.{figure(one['bonusFrom'])}" if raised else None),
            })
        return out

    def coral_list(self) -> list[dict[str, Any]]:
        """The corals: `Module:CoralReef`'s corals table reads them."""
        return _corals(self.source)
