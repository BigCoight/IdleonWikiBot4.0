"""``Module:JellyOperator/data.json``: the Jelly Operator's upgrades, obstructions and cells.

- **Upgrades** (`JellyUpgradeRepo`, `JellyRulesFacts`): every upgrade in the
  buying order, each needing the one before it; ``row`` is its ``JellyUPG``
  row, which names its picture (``JellyUpg<row>``). The Research level it needs,
  the bonus per level, the price of its first level and the growth per level
  (the game's ``UpgCost``, before the Lower Cholesterol discount), and every
  level's price summed where the levels stop (``costToMax``, none past 998,
  which the game never stops). An upgrade capped at 0 cannot be bought and has
  no price. ``curve`` is what the text's ``{`` stands for (and ``}``, one plus
  it in hundredths); ``dollarCurve`` what ``$`` stands for where the screen
  fills it from the upgrade's own level (`JellyUpgradeFillRepo`), and
  ``dollarReadsSave`` where it reads the operation's state.
- **Fevers** (`JellyFeverFacts`): the Feverizer's level *L* lets the player pick
  among the first *L*; its row carries ``fevers``, each level with the fever it
  adds. A ``{`` in a fever's effect is one the screen fills with nothing.
- **Obstructions** (`JellyObstructionRepo`, `JellyRulesFacts`): in the fight
  order (obstruction ``number`` is drawn as ``JellyOp<number - 1>``), with HP, the seconds an operation lasts, the seconds between kills
  once Critical Condition starts, and the bonus text filled as the bonus
  screen fills it. ``Nothing_yet...`` is no bonus: ``bonus`` is none.
- **Cells** (`JellyCellRepo`, `JellyRulesFacts`, `JellyUpgradeRepo`): the cells a
  player can own, by the game's index (their picture is ``JellyUnit<index>``), with the Cultivation upgrade that offers each, its slots,
  base damage, seconds between attacks and base DPS (the cell screen's
  ``DMG * 60 / MainAtkCD``).
- **Cell levels** (`JellyRulesFacts`): the EXP to leave each level and the EXP
  from level 0, at LV 0 to 10 and every 5 to 50.

Every table is declared.
"""

from __future__ import annotations

from collections.abc import Mapping
from fractions import Fraction
from typing import Any

from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.logic.series import geometric
from idleonwikibot.core.wiki.cost_formula import check
from idleonwikibot.core.wiki.cost_formula import geometric as cost_geometric
from idleonwikibot.core.wiki.cost_formula import number as formula_number
from idleonwikibot.core.wiki.curves import curve, fitted_curve, whole
from idleonwikibot.core.wiki.effect_notes import noted
from idleonwikibot.core.wiki.numbers import figure, multiplier, price
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Subject, Table
from idleonwikibot.core.wiki.subject_values import value_name
from idleonwikibot.core.wiki.upgrade_caps import cap_fields
from idleonwikibot.models._core.types import GameText, spaced
from idleonwikibot.models.world_7.jelly_operation.jelly_rules import JellyRules
from idleonwikibot.models.world_7.jelly_operation.jelly_upgrade_fill import (
    JellyUpgradeFill,
)
from idleonwikibot.models.world_7.sushi import SushiStationUpgrade
from idleonwikibot.overrides.constants import pending
from idleonwikibot.overrides.constants.world_7.jelly_operation import NO_LIMIT
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.world_7.jelly_operation.jelly_cell_repo import JellyCellRepo
from idleonwikibot.repos.world_7.jelly_operation.jelly_fever_facts import JellyFeverFacts
from idleonwikibot.repos.world_7.jelly_operation.jelly_obstruction_repo import (
    JellyObstructionRepo,
)
from idleonwikibot.repos.world_7.jelly_operation.jelly_rules_facts import JellyRulesFacts
from idleonwikibot.repos.world_7.jelly_operation.jelly_upgrade_fill_repo import (
    JellyUpgradeFillRepo,
)
from idleonwikibot.repos.world_7.jelly_operation.jelly_upgrade_repo import (
    JellyUpgradeRepo,
)
from idleonwikibot.views.upgrade_caps import row_tops, upgrade_caps

#: A max level above this is none: ``CanWeBuyUpg`` lets any level through.

#: The bonus text the game writes for an obstruction that gives nothing.
NO_BONUS = "Nothing_yet..."

#: Frames a second: the operation's timer loses 1/60 a frame.
FRAMES = pending(60)

#: The cell levels drawn: each to 10, then every 5 to 50.
CELL_LEVELS = (*range(11), *range(15, 51, 5))
JELLY = ("JellyOperation", "UpgradeQTY")  # the branch answering an upgrade's amount


def upgrade_rows(source: Source, rules: JellyRules) -> list[dict[str, Any]]:
    """Every upgrade, in the buying order."""
    screen = {int(one.row): one for one in source.repo(JellyUpgradeFillRepo).as_list}
    fevers = [
        {"name": spaced(one.name), "effect": [spaced(line).replace("{", "") for line in one.effect]}
        for one in source.repo(JellyFeverFacts).as_list
    ]
    cells = dict(zip(rules.cultivation_upgrades, _cells_in_order(source, rules), strict=True))
    caps = upgrade_caps(source, *JELLY, row_tops(source, *JELLY, NO_LIMIT))
    rows: list[dict[str, Any]] = []
    for row, one in enumerate(source.repo(JellyUpgradeRepo).as_list):
        position = int(one.display_order)
        if position < 0:
            continue
        fever = fevers if row == rules.fever_upgrade else None
        rows.append(_upgrade(one, row, position, rules, fever, cells.get(row)))
        rows[-1].update(_dollar(screen.get(row)), **cap_fields(caps.of(row)))
    rows.sort(key=lambda upgrade: int(upgrade["order"]))
    return rows


def _cells_in_order(source: Source, rules: JellyRules) -> list[str]:
    """The cell each Cultivation upgrade offers, in the order they are bought.

    The screen offers cell *k* once *k + 1* Cultivations are owned, and each
    needs the upgrade before it, so the *k*-th Cultivation in the buying order
    offers cell *k*. Returned in ``cultivation_upgrades`` order.
    """
    upgrades = source.repo(JellyUpgradeRepo).as_list
    bought = sorted(rules.cultivation_upgrades, key=lambda row: int(upgrades[row].display_order))
    names = [spaced(cell.name) for cell in source.repo(JellyCellRepo).as_list]
    by_row = {row: names[at] for at, row in enumerate(bought) if at < len(names)}
    return [by_row.get(row, "") for row in rules.cultivation_upgrades]


def _upgrade(
    one: SushiStationUpgrade,
    row: int,
    position: int,
    rules: JellyRules,
    fevers: list[dict[str, Any]] | None,
    cell: str | None,
) -> dict[str, Any]:
    """One upgrade's row."""
    most = int(one.max_level)
    per = float(one.bonus_per_level)
    base, growth = float(one.cost_multiplier), float(one.cost_exponent)
    first = rules.price(position, base, growth, 0) if most > 0 else None
    total = None
    if first is not None and most <= NO_LIMIT:
        total = geometric(first, Fraction(str(growth)), most)
    upgrade: dict[str, Any] = {
        "order": position + 1,
        "row": row,
        "name": spaced(one.name),
        "text": spaced(one.description),
        "maxLevel": most,
        "perLevel": whole(per),
        "curve": curve("add", per=per),
        "researchLevel": rules.research_level(position),
        "firstCost": price(first) if first is not None else None,
        "costMultiplier": whole(growth),
        "costToMax": price(total) if total is not None else None,
        # The next level at level L, before discounts: the first level's price x
        # growth^L, as the game's jelly UpgCost.
        "costFormula": cost_geometric(float(first), growth) if first is not None else None,
    }
    if cell:
        upgrade["cell"] = cell
    if fevers is not None:
        upgrade["fevers"] = [{"level": level, **fever} for level, fever in enumerate(fevers[:most], start=1)]
    return upgrade


def _dollar(fill: JellyUpgradeFill | None) -> dict[str, Any]:
    """An upgrade's ``$``: ``dollarCurve`` where the screen fills it from the
    upgrade's level, ``dollarReadsSave`` where it reads the operation's state."""
    if fill is None:
        return {}
    drawn = fitted_curve(fill.curve)
    return noted({"dollarCurve": drawn} if drawn is not None else {"dollarReadsSave": True}, fill)



def obstruction_rows(source: Source, rules: JellyRules) -> list[dict[str, Any]]:
    """Every obstruction, in the fight order."""
    rows = []
    for one in source.repo(JellyObstructionRepo).as_list:
        position = int(one.position)
        text = str(one.bonus.raw if isinstance(one.bonus, GameText) else one.bonus)
        amount = float(one.bonus_amount)
        bonus = None
        if text != NO_BONUS:
            bonus = spaced(text.replace("{", str(int(amount + 0.5))).replace("}", multiplier(1 + amount / 100)))
        rows.append(
            {
                "number": position + 1, "index": position,
                "name": spaced(one.name),
                "hp": whole(rules.obstruction_hp(position)),
                "seconds": whole(rules.obstruction_time(position)),
                "killEvery": round(rules.obstruction_attack(position) / FRAMES, 4),
                "bonus": bonus,
            }
        )
    return rows


def cell_rows(source: Source, rules: JellyRules) -> list[dict[str, Any]]:
    """Every cell a player can own, in the game's order."""
    offered = dict(zip(_cells_in_order(source, rules), rules.cultivation_upgrades, strict=True))
    upgrades = source.repo(JellyUpgradeRepo).as_list
    rows = []
    for cell in source.repo(JellyCellRepo).as_list:
        if not cell.obtainable:
            continue
        name = spaced(cell.name)
        passive = spaced(cell.passive).strip()
        row = offered.get(name)
        rows.append(
            {
                "index": int(cell.index),
                "name": name,
                "upgrade": spaced(upgrades[row].name) if row is not None else None,
                "slots": cell.size,
                "damage": whole(cell.damage),
                "attackEvery": round(float(cell.attack_frames) / FRAMES, 4),
                "dps": round(float(cell.damage) * FRAMES / float(cell.attack_frames), 4),
                "passive": None if passive in ("", "None") else passive,
                "special": spaced(cell.special).replace("{", figure(rules.organelle_speed)) or None,
            }
        )
    return rows


def cell_level_rows(rules: JellyRules) -> list[dict[str, Any]]:
    """The EXP each drawn level needs, and the EXP from level 0 to it."""
    rows = []
    for level in CELL_LEVELS:
        before = sum(rules.exp_to_level(one) for one in range(level))
        rows.append(
            {
                "level": level,
                "expToNext": round(rules.exp_to_level(level), 2),
                "expFromZero": round(before, 2),
                "damageBonus": whole(level * 100 / rules.level_damage_divisor),
            }
        )
    return rows


def cell_damage_formula(rules: JellyRules) -> str:
    """A cell's damage bonus at level ``L``: ``L × 100 ÷ divisor``."""
    return check(f"L * 100 / {formula_number(float(rules.level_damage_divisor))}")


def cell_exp_formula(rules: JellyRules) -> str:
    """The EXP a cell at level ``L`` needs to reach the next."""
    return cost_geometric(float(rules.exp_base), float(rules.exp_growth))


def _effect(upgrade: dict[str, Any]) -> str:
    """The upgrade's text without a line reporting the operation's state where the
    screen fills its ``$`` from the save ("You currently have $ ...")."""
    lines = upgrade["text"].split("@")
    if upgrade.get("dollarReadsSave"):
        lines = [line for line in lines if not line.strip().startswith("You currently")]
    return "@".join(lines)


class JellyOperator(Subject):
    """The Jelly Operator's upgrades and their levels, obstructions, cells and cell levels."""

    place = Place("Jelly Operation")

    # Every upgrade in the buying order. Typed a level, its costs from the bot's
    # formula, before discounts; one capped at 0 cannot be bought.
    upgrades = Table("upgrade_table_rows", key="name", files={"image_file": "JellyUpg{row}.png"})
    obstructions = Table[Mapping[str, Json]](
        "obstruction_table_rows",
        key="name",
        files={"image_file": "JellyOp{index}.png"},
    )
    cells = Table("cell_table_rows", key="name", files={"image_file": "JellyUnit{index}.png"})
    # Any level, past the listed ones, from the bot's formulas, in the box over it.
    cellLevels = Table("cell_level_table_rows", key="level", values="box_values")

    def _rules(self) -> JellyRules | None:
        return self.source.repo(JellyRulesFacts).row()

    def upgrade_table_rows(self) -> list[dict[str, Any]]:
        rules = self._rules()
        if rules is None:
            return []
        out = []
        for one in upgrade_rows(self.source, rules):
            most = one["maxLevel"]
            out.append({
                "name": one["name"], "order": one["order"], "row": one["row"],
                "max_level": most if most <= NO_LIMIT else None,
                "effect": _effect(one), "curve": one["curve"], "dollarCurve": one.get("dollarCurve"),
                "dollarNote": one.get("dollarNote"),
                "offers": f"<br>Offers the [[#Cells|{one['cell']}]] cell." if one.get("cell") else None,
                "researchLevel": one["researchLevel"], "firstCost": one["firstCost"],
                "cost_formula": one["costFormula"] if most > 1 else None,
                "growth": one["costMultiplier"] if most > 1 else None,
                "costToMax": one["costToMax"], "caps": one["caps"], "capNote": one["capNote"],
            })
            if "fevers" in one:
                out[-1]["fevers"] = [{"level": fever["level"], "name": fever["name"], "effect": " ".join(fever["effect"])}
                                     for fever in one["fevers"]]
        return out

    def obstruction_table_rows(self) -> list[dict[str, Any]]:
        rules = self._rules()
        return obstruction_rows(self.source, rules) if rules is not None else []

    def cell_table_rows(self) -> list[dict[str, Any]]:
        rules = self._rules()
        return cell_rows(self.source, rules) if rules is not None else []

    def cell_level_table_rows(self) -> list[dict[str, Any]]:
        rules = self._rules()
        return cell_level_rows(rules) if rules is not None else []

    def box_values(self) -> dict[str, str]:
        """The cell levels' box formulas, by the name its layout reads each by."""
        return {value_name(label): formula for label, formula in self.cell_level_outputs()}

    def cell_level_outputs(self) -> tuple[tuple[str, str], ...]:
        """The box's outputs: a cell's EXP to the next level, from level 0, and its
        damage bonus, at any level, from the build's own numbers."""
        rules = self._rules()
        if rules is None:
            return ()
        exp = cell_exp_formula(rules)
        return (("EXP to Next LV", exp), ("EXP from LV 0", f"sumlevels(0, L, {exp})"),
                ("Damage Bonus %", cell_damage_formula(rules)))
