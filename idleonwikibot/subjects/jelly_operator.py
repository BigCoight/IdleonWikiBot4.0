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
  ``dollarReadsSave`` where it reads the operation's state. An upgrade with 2
  to ``TIERED_MOST`` levels carries
  ``levels``: each level's marks filled, its price and the sum to it.
- **Fevers** (`JellyFeverFacts`): the Feverizer's level *L* lets the player pick
  among the first *L*; each level of its table names the fever it adds. A
  ``{`` in a fever's effect is one the screen fills with nothing.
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

Every table is declared. The levels of each upgrade with a few are one table
per upgrade, each under its heading; ``upgrade=`` (``only=`` before) names
which. A level's Effect column shows only where the level changes the text,
its Fever column only for the Feverizer.
"""

from __future__ import annotations

from fractions import Fraction
from typing import Any

from idleonwikibot.core.wiki import columns as col
from idleonwikibot.core.wiki.cost_formula import check
from idleonwikibot.core.wiki.cost_formula import geometric as cost_geometric
from idleonwikibot.core.wiki.cost_formula import number as formula_number
from idleonwikibot.core.wiki.curves import curve, fitted_curve, whole
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import AtLevel, Sections, Subject, Table
from idleonwikibot.facts.world7.jelly_rules import JELLY_RULES
from idleonwikibot.models.types import GameText
from idleonwikibot.models.world7.jelly_rules import JellyRules
from idleonwikibot.models.world7.jelly_upgrade_fill import JellyUpgradeFill
from idleonwikibot.models.world7.sushi import SushiStationUpgrade
from idleonwikibot.repos.published import published
from idleonwikibot.repos.world7.jelly_cell_repo import JellyCellRepo
from idleonwikibot.repos.world7.jelly_fever_facts import JellyFeverFacts
from idleonwikibot.repos.world7.jelly_obstruction_repo import JellyObstructionRepo
from idleonwikibot.repos.world7.jelly_upgrade_fill_repo import JellyUpgradeFillRepo
from idleonwikibot.repos.world7.jelly_upgrade_repo import JellyUpgradeRepo
from idleonwikibot.subjects.shared import geometric, multiplier, price

#: A max level above this is none: ``CanWeBuyUpg`` lets any level through.
NO_LIMIT = 998

#: The most levels an upgrade may have and still carry a table of each level.
TIERED_MOST = 25

#: The bonus text the game writes for an obstruction that gives nothing.
NO_BONUS = "Nothing_yet..."

#: Frames a second: the operation's timer loses 1/60 a frame.
FRAMES = 60

#: The cell levels drawn: each to 10, then every 5 to 50.
CELL_LEVELS = (*range(11), *range(15, 51, 5))


def said(text: object) -> str:
    """The game's text with its underscores made spaces."""
    raw = text.raw if isinstance(text, GameText) else str(text)
    return raw.replace("_", " ")


def number(value: float) -> str:
    """A value as a mark is filled with it: whole where whole, ten digits at most."""
    return f"{value:.10g}"


def dollars(rules: JellyRules) -> dict[int, tuple[str, Any]]:
    """The upgrades whose ``$`` the screen fills from their own level, for the levels table.

    Each is the ``JellyUPG`` row and a function of the upgrade's total bonus
    giving the fill at one level, as the screen formats it: Viral Injection's
    cap on Virus cells, Cell Mutilation's damage per cell level, Stronkroid's
    Steroid speed and Lower Cholesterol's discount. The first of each pair is
    no longer published: the notation is ``dollarCurve``, from
    `JellyUpgradeFillRepo`, which runs the screen's own expressions.
    """
    return {
        rules.viruses_upgrade: (
            f"{number(rules.viruses_base)} + {{per}}",
            lambda total: number(rules.viruses_base + total),
        ),
        rules.level_damage_upgrade: ("1 + {per}", lambda total: number(1 + total)),
        rules.steroid_upgrade: (
            f"({number(1 + rules.steroid_base / 100)} + {{per100}})",
            lambda total: multiplier(1 + (rules.steroid_base + total) / 100),
        ),
        rules.discount_upgrade: (
            "100 × (1 − 1 / (1 + {per100}))",
            lambda total: number(round(10000 * (1 - 1 / (1 + total / 100))) / 100),
        ),
    }


def upgrade_rows(source: Source, rules: JellyRules) -> list[dict[str, Any]]:
    """Every upgrade, in the buying order."""
    fills = dollars(rules)
    screen = {int(one.row): one for one in source.repo(JellyUpgradeFillRepo).as_list}
    fevers = [
        {"name": said(one.name), "effect": [said(line).replace("{", "") for line in one.effect]}
        for one in source.repo(JellyFeverFacts).as_list
    ]
    cells = dict(zip(rules.cultivation_upgrades, _cells_in_order(source, rules), strict=True))
    rows: list[dict[str, Any]] = []
    for row, one in enumerate(source.repo(JellyUpgradeRepo).as_list):
        position = int(one.display_order)
        if position < 0:
            continue
        fever = fevers if row == rules.fever_upgrade else None
        rows.append(_upgrade(one, row, position, rules, fills.get(row), fever, cells.get(row)))
        rows[-1].update(_dollar(screen.get(row)))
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
    names = [said(cell.name) for cell in source.repo(JellyCellRepo).as_list]
    by_row = {row: names[at] for at, row in enumerate(bought) if at < len(names)}
    return [by_row.get(row, "") for row in rules.cultivation_upgrades]


def _upgrade(
    one: SushiStationUpgrade,
    row: int,
    position: int,
    rules: JellyRules,
    fill: tuple[str, Any] | None,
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
        "name": said(one.name),
        "text": said(one.description),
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
    if 1 < most <= TIERED_MOST:
        levels = []
        paid = Fraction(0)
        for level in range(1, most + 1):
            cost = rules.price(position, base, growth, level - 1)
            paid += cost
            bonus = per * level
            marks = {"{": number(bonus), "}": multiplier(1 + bonus / 100)}
            if fill is not None:
                marks["$"] = fill[1](bonus)
            entry: dict[str, Any] = {"level": level, "marks": marks, "cost": price(cost), "costTotal": price(paid)}
            if fevers is not None and level <= len(fevers):
                entry["fever"] = fevers[level - 1]
            levels.append(entry)
        upgrade["levels"] = levels
    return upgrade


def _dollar(fill: JellyUpgradeFill | None) -> dict[str, Any]:
    """An upgrade's ``$``: ``dollarCurve`` where the screen fills it from the
    upgrade's level, ``dollarReadsSave`` where it reads the operation's state."""
    if fill is None:
        return {}
    drawn = fitted_curve(fill.curve)
    return {"dollarCurve": drawn} if drawn is not None else {"dollarReadsSave": True}


def obstruction_rows(source: Source, rules: JellyRules) -> list[dict[str, Any]]:
    """Every obstruction, in the fight order."""
    rows = []
    for one in source.repo(JellyObstructionRepo).as_list:
        position = int(one.position)
        text = str(one.bonus.raw if isinstance(one.bonus, GameText) else one.bonus)
        amount = float(one.bonus_amount)
        bonus = None
        if text != NO_BONUS:
            bonus = said(text.replace("{", str(int(amount + 0.5))).replace("}", multiplier(1 + amount / 100)))
        rows.append(
            {
                "number": position + 1,
                "name": said(one.name),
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
        name = said(cell.name)
        passive = said(cell.passive).strip()
        row = offered.get(name)
        rows.append(
            {
                "index": int(cell.index),
                "name": name,
                "upgrade": said(upgrades[row].name) if row is not None else None,
                "slots": cell.size,
                "damage": whole(cell.damage),
                "attackEvery": round(float(cell.attack_frames) / FRAMES, 4),
                "dps": round(float(cell.damage) * FRAMES / float(cell.attack_frames), 4),
                "passive": None if passive in ("", "None") else passive,
                "special": said(cell.special).replace("{", number(rules.organelle_speed)) or None,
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


def _level_effect(upgrade: dict[str, Any], marks: dict[str, str]) -> str | None:
    """The lines of the upgrade's text a level changes: those holding a mark the
    level fills, without the running totals; none where no line does."""
    kept = [line for line in upgrade["text"].split("@")
            if not line.strip().lower().startswith(("total bonus", "cost resets in"))
            and ("{" in line or "}" in line or ("$" in marks and "$" in line))]
    return "@".join(kept) if kept else None


def _centred(head: str | None, field: str, **kw: Any) -> col.Amount:
    """An amount in a centred cell; a dash where there is none."""
    return col.amount(head, field, align="center", **kw)


class JellyOperator(Subject):
    """The Jelly Operator's upgrades and their levels, obstructions, cells and cell levels."""

    # Every upgrade in the buying order. Typed a level, its costs from the bot's
    # formula, before discounts; one capped at 0 cannot be bought.
    upgrades = Table(
        "upgrade_table_rows", key="name", caption="Upgrades", max_level="max_level",
        columns=[
            _centred("#", "order"),
            col.picture('colspan="2" | Upgrade', file="JellyUpg{row}.png", id="image", align="center"),
            col.plain(None, "name", bold=True),
            _centred("Max LV", "max_level", id="max", empty="No limit"),
            # { the bonus, } it as a multiplier, $ what the screen fills from
            # the upgrade's own level; then the cell a Cultivation offers.
            col.text("Effect", "effect", without_totals=True, fill={
                "{": col.per_level(field="curve"),
                "}": col.per_level(field="curve", form="multi"),
                "$": col.per_level(field="dollarCurve"),
            }, then=[col.plain(field="offers")]),
            _centred("Research LV", "researchLevel", id="research"),
            col.costs("First Cost", formula="cost_formula", max="max_level", note="Before discounts.",
                      today=col.amount(field="firstCost", empty="Cannot be bought"), id="first", align="center"),
            _centred("Cost ×/LV", "growth"),
            _centred("Cost to Max", "costToMax", id="total"),
        ],
    )
    # A table of each level for the upgrades with a few, each under a heading.
    tiers = Table(
        "tier_rows", key="key", caption="Upgrade Tiers", form="table", filters=("upgrade",),
        sections=Sections("upgrade", heading=" {value} ", level=4),
        columns=[
            _centred("LV", "level"),
            col.text("Effect", "level_text", id="effect", trim=True, fill={
                "{": col.plain(field="bonus"), "}": col.plain(field="times"), "$": col.plain(field="dollar"),
            }),
            col.plain("Fever Unlocked", "fever_name", id="fever", bold=True, trim=True,
                      then=[col.plain(field="fever_effect", before="<br>")]),
            _centred("Cost of LV", "cost"),
            _centred("Total Cost", "costTotal", id="total"),
        ],
    )
    obstructions = Table(
        "obstruction_table_rows", key="name", caption="Obstructions",
        columns=[
            _centred("#", "number"),
            col.picture('colspan="2" | Obstruction', file=lambda row: f"JellyOp{row['number'] - 1}.png", id="image",
                        align="center"),
            col.plain(None, "name", bold=True),
            _centred("HP", "hp"),
            _centred("Time Limit", "seconds", after=" s"),
            _centred("Critical Condition Kill Every", "killEvery", id="kill", after=" s"),
            col.text("Bonus for Removing It", "bonus", empty="&mdash;"),
        ],
    )
    cells = Table(
        "cell_table_rows", key="name", caption="Cells",
        columns=[
            col.picture('colspan="2" | Cell', file="JellyUnit{index}.png", id="image", align="center"),
            col.plain(None, "name", bold=True),
            col.plain("Unlocked By", "upgrade", empty="&mdash;"),
            _centred("Slots", "slots"),
            _centred("Base DMG", "damage"),
            _centred("Attacks Every", "attackEvery", id="attack", after=" s"),
            _centred("Base DPS", "dps"),
            col.text("Passive (All Cells)", "passive", empty="&mdash;"),
            col.text("Special", "special", empty="&mdash;", screen="Jelly Operator Cells"),
        ],
    )
    # Any level, past the listed ones, from the bot's formulas, in the box over it.
    cellLevels = Table(  # noqa: N815 - the wiki's name for the table
        "cell_level_table_rows", key="level", caption="Cell Levels", form="table",
        at_level=AtLevel("cellLevels", "Cell LV", "cell_level_outputs", least=0),
        columns=[
            _centred("LV", "level"),
            _centred("EXP to Next LV", "expToNext", id="next"),
            _centred("EXP from LV 0", "expFromZero", id="total"),
            _centred("Cell DMG Bonus", "damageBonus", id="damage", before="+", after="%"),
        ],
    )

    def _rules(self) -> JellyRules | None:
        return self.source.repo(published(JELLY_RULES)).row()

    def call_for(self, function: str, args: str, page: str | None = None) -> tuple[str, str]:
        """``only=`` (the upgrades whose levels to draw) is ``upgrade=``."""
        return function, args.replace("only=", "upgrade=")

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
                "offers": f"<br>Offers the [[#Cells|{one['cell']}]] cell." if one.get("cell") else None,
                "researchLevel": one["researchLevel"], "firstCost": one["firstCost"],
                "cost_formula": one["costFormula"] if most > 1 else None,
                "growth": one["costMultiplier"] if most > 1 else None,
                "costToMax": one["costToMax"],
            })
        return out

    def tier_rows(self) -> list[dict[str, Any]]:
        rules = self._rules()
        if rules is None:
            return []
        out = []
        for one in upgrade_rows(self.source, rules):
            for level in one.get("levels", []):
                marks, fever = level["marks"], level.get("fever")
                out.append({
                    "key": f"{one['name']} {level['level']}", "upgrade": one["name"], "level": level["level"],
                    "level_text": _level_effect(one, marks),
                    "bonus": marks["{"], "times": marks["}"], "dollar": marks.get("$"),
                    "fever_name": fever["name"] if fever else None,
                    "fever_effect": " ".join(fever["effect"]) if fever else None,
                    "cost": level["cost"], "costTotal": level["costTotal"],
                })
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

    def cell_level_outputs(self) -> tuple[tuple[str, str], ...]:
        """The box's outputs: a cell's EXP to the next level, from level 0, and its
        damage bonus, at any level, from the build's own numbers."""
        rules = self._rules()
        if rules is None:
            return ()
        exp = cell_exp_formula(rules)
        return (("EXP to Next LV", exp), ("EXP from LV 0", f"sumlevels(0, L, {exp})"),
                ("Damage Bonus %", cell_damage_formula(rules)))
