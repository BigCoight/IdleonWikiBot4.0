"""``Module:CoralReef/data.json``: the Coral Reef, Coral Kid and Dancing Coral.

- **Fish** (`CoralReefFishRepo`, `MapNameRepo`): each reef fish, the POW it
  needs (a mantissa and a power of ten in the game) and the map its cage is on.
- **Coral Kid** (`CoralKidUpgradeRepo`, `CoralRulesRepo`): each upgrade's text,
  and from the game's code its cost, cost growth, bonus curve and unlock.
- **Dancing Coral** (`DancingCoralUpgradeRepo`, `CoralRulesRepo`): each coral's cost,
  bonus text, amount per level, the shrine it raises and by how many levels,
  and the shrine level its bonus counts from.
- **Corals** (`CoralReefUpgradeRepo`, `CoralReefFillRepo`): each reef coral's text,
  most levels, base cost and cost growth (a level costs ``base * growth^level``,
  ``ReefCost``), each mark's amount per level where the screen fills it so, and
  ``fills``: each mark as a curve of the coral's level, the coral's own share
  where another system adds to it.
  The game's placeholders (``Orange...``) are left out. Pillar Coral's levels
  unlock Sneaking upgrades (`SneakingUpgradeRepo`'s ``coral_level_required``);
  Anemone Coral's add the Tome Epilogue's bonuses in order (`TomeEpilogueBonusRepo`).

The fish, Coral Kid and Dancing Coral tables are declared; the corals, each
with its level list folded inside its bonus, stay drawn by ``Module:CoralReef``,
which reads ``corals``. The keys the unconverted module reads are published
beside the declared tables until nothing reads them.
"""

from __future__ import annotations

import re
from typing import Any

from idleonwikibot.core.wiki import columns as col
from idleonwikibot.core.wiki.columns import Field, Noted
from idleonwikibot.core.wiki.cost_formula import geometric
from idleonwikibot.core.wiki.curves import curve, fitted_curve
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Subject, Table
from idleonwikibot.models.types import GameText
from idleonwikibot.models.world7.coral_rules import CoralRules
from idleonwikibot.repos.misc.map_name_repo import MapNameRepo
from idleonwikibot.repos.world6.sneaking_upgrade_repo import SneakingUpgradeRepo
from idleonwikibot.repos.world7.coral_kid_upgrade_repo import CoralKidUpgradeRepo
from idleonwikibot.repos.world7.coral_reef_fill_repo import CoralReefFillRepo
from idleonwikibot.repos.world7.coral_reef_fish_repo import CoralReefFishRepo
from idleonwikibot.repos.world7.coral_reef_upgrade_repo import CoralReefUpgradeRepo
from idleonwikibot.repos.world7.coral_rules_repo import CoralRulesRepo
from idleonwikibot.repos.world7.dancing_coral_upgrade_repo import DancingCoralUpgradeRepo
from idleonwikibot.repos.world7.tome_epilogue_bonus_repo import TomeEpilogueBonusRepo

#: The corals whose levels unlock a list of their own: Anemone Coral's adds the
#: Tome Epilogue's bonuses, Pillar Coral's Sneaking's upgrades.
ANEMONE, PILLAR = 2, 3

#: A coral the game has not written yet: one word and an ellipsis (``Orange...``).
PLACEHOLDER = re.compile(r"^\w+\.\.\.$")


def said(text: object) -> str:
    """The game's text with its underscores made spaces."""
    raw = text.raw if isinstance(text, GameText) else str(text)
    return raw.replace("_", " ")


def _kid_curve(bonus: Any) -> dict[str, Any] | None:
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
        "cost": rules.kid_base * rules.kid_position_growth**index,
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
    fills = source.repo(CoralReefFillRepo).as_list
    out = []
    for at, one in enumerate(source.repo(CoralReefUpgradeRepo).as_list):
        text = said(one.desc)
        if PLACEHOLDER.match(text):
            continue
        row: dict[str, Any] = {
            "index": at, "text": text, "maxLevel": one.max_level,
            "costBase": one.cost_base, "costGrowth": one.cost_scaling,
            "costFormula": geometric(float(one.cost_base), float(one.cost_scaling)),
            "perLevel": {fill.mark: fill.per_level for fill in fills if fill.coral == at and fill.per_level},
            "fills": {fill.mark: drawn for fill in fills
                      if fill.coral == at and (drawn := fitted_curve(fill.curve)) is not None},
        }
        if at == PILLAR:
            unlocks = [u for u in source.repo(SneakingUpgradeRepo).as_list if u.coral_level_required]
            row["levels"] = [{"level": u.coral_level_required, "upgrade": said(u.name)}
                             for u in sorted(unlocks, key=lambda u: u.coral_level_required or 0)]
        if at == ANEMONE:
            bonuses = source.repo(TomeEpilogueBonusRepo).as_list[: int(one.max_level)]
            row["levels"] = [{"level": n + 1, "bonus": str(b.bonus)} for n, b in enumerate(bonuses)]
        out.append(row)
    return out


def _fish(source: Source) -> list[dict[str, Any]]:
    maps = source.repo(MapNameRepo).as_list
    return [
        {"index": one.index, "pow": one.pow_mantissa * 10 ** one.pow_exponent, "mapId": one.map_id,
         "place": said(maps[int(one.map_id)].name) if int(one.map_id) < len(maps) else None}
        for _key, one in source.repo(CoralReefFishRepo).items()
    ]


def _kid(source: Source) -> list[dict[str, Any]]:
    rules = source.repo(CoralRulesRepo).by_key.get("coral")
    return [
        _with_cost({"index": one.index, "text": said(one.description), **kid_rules(rules, one.index)})
        for _key, one in source.repo(CoralKidUpgradeRepo).items()
    ]


def _dancing(source: Source) -> list[dict[str, Any]]:
    rules = source.repo(CoralRulesRepo).by_key.get("coral")
    return [
        {"index": one.index, "cost": one.cost, "text": said(one.bonus),
         "perLevel": one.bonus_per_level, "curve": curve("add", per=one.bonus_per_level),
         "shrine": said(one.shrine),
         "currency": (said(rules.dancing_currencies[one.index])
                      if rules and one.index < len(rules.dancing_currencies) else None),
         "shrineLevels": rules.shrine_levels if rules else None,
         "bonusFrom": rules.bonus_from if rules else None}
        for _key, one in source.repo(DancingCoralUpgradeRepo).items()
    ]


#: Fish i is drawn by the game as its Fishie<i> sprite, and unlocks coral i,
#: drawn as the reef's picture of it: the wiki's files of both, by i.
FISH_FILES = {0: "Coral Fishy Yellow.gif", 2: "Coral Fishy Purple.gif", 3: "Coral Fishy Green.gif",
              4: "Coral Fishy Grey.gif"}
CORAL_FILES = {0: "Brain Coral.png", 2: "Anemone Coral.png", 3: "Pillar Coral.png", 4: "Paragorgia Coral.png"}


def _figure(value: float) -> str:
    return f"{value:.10g}"


def _without_saved(text: str) -> str:
    """The game's text without the player's running totals: a "Total Bonus: ..."
    tail, and lines reporting the player's own figures ($, ^)."""
    kept = []
    for line in text.split("@"):
        line = re.sub(r"\s*Total Bonus:.*$", "", line, flags=re.S)
        if not re.search(r"[$^]", line):
            kept.append(line)
    return "@".join(kept)


def _marks(field: str) -> dict[str, Any]:
    """The marks a curve fills: `{` its value, `}` one plus it in hundredths."""
    return {"{": col.per_level(field=field), "}": col.per_level(field=field, form="multi")}


class CoralReef(Subject):
    """The reef's fish, Coral Kid's upgrades and the Dancing Corals; the corals stay drawn by the module."""

    # A coral's name is the wiki's (the game draws corals only as pictures): a
    # note's coralName on the fish table.
    fish = Table(
        "fish_rows", key="index", caption="Fish",
        columns=[
            col.picture(" Fish ", file="{fish_picture}", id="image", size=100),
            col.picture(" Coral Unlocked ", file="{coral_picture}", id="coral", size=40,
                        then=[col.plain(noted=Noted("coralName"), before=" ")]),
            col.area(" Location ", "place"),
            col.amount(" POW Required", "pow"),
        ],
    )
    # A note's `after` is a line under the game's text.
    kid = Table(
        "kid_rows", key="number", caption="Coral Kid Upgrades",
        columns=[
            col.plain("Upgrade #", "number"),
            col.text("Effect", "effect_text", id="effect", fill=_marks("curve"),
                     under=[col.plain(noted=Noted("after"))]),
            col.choose("Unlocked at", by=Field("unlock_kind"), id="unlock", kinds={
                "cost": col.amount(field="unlock_cost", after=Field("unlock_after")),
                "level": col.amount(field="unlock_level", before="Total Divinity level "),
            }),
            # Typed a level, its costs from the formula.
            col.costs("Upgrade cost", id="cost", formula="cost_formula", today=col.amount(
                field="cost", before="'''Base: '''", then=[
                    col.number(field="cost_growth", format="%.10g", before="<br>'''Increment: ''' ", after="x"),
                ])),
        ],
    )
    dancing = Table(
        "dancing_rows", key="number", caption="Upgrades",
        columns=[
            col.template("Coral Type", "Icons", "{currency}", id="coral", field="currency", empty="",
                         text="{currency}"),
            col.amount("Cost", "cost"),
            col.plain("Bonus", "first_line", id="bonus", under=[
                col.text(field="text", fill=_marks("curve"), screen="Coral Reef Dancing", after=Field("bonus_after")),
            ]),
        ],
    )

    def fish_rows(self) -> list[dict[str, Any]]:
        return _fish(self.source)

    def fish_picture(self, one: dict[str, Any]) -> str:
        return FISH_FILES.get(int(one["index"]), "")

    def coral_picture(self, one: dict[str, Any]) -> str:
        return CORAL_FILES.get(int(one["index"]), "")

    def kid_rows(self) -> list[dict[str, Any]]:
        out = []
        for one in _kid(self.source):
            unlock = "cost" if one.get("unlockCost") else "level" if one.get("unlockLevel") else None
            chance = one.get("unlockChance")
            out.append({
                "number": one["index"] + 1, "effect_text": _without_saved(one["text"]), "curve": one.get("curve"),
                "unlock_kind": unlock, "unlock_cost": one.get("unlockCost"), "unlock_level": one.get("unlockLevel"),
                "unlock_after": (f" Divinity PTS ({_figure(100 * chance)}% chance)"
                                 if unlock == "cost" and chance is not None else None),
                "cost": one.get("cost"), "cost_growth": one.get("costGrowth"), "cost_formula": one.get("costFormula"),
            })
        return out

    def dancing_rows(self) -> list[dict[str, Any]]:
        out = []
        for one in _dancing(self.source):
            raised = one["shrineLevels"]
            out.append({
                "number": one["index"] + 1, "currency": one["currency"], "cost": one["cost"],
                "text": one["text"], "curve": one["curve"],
                "first_line": f"+{_figure(raised)} Max LV for {one['shrine']}" if raised else one["shrine"],
                "bonus_after": (f" per {one['shrine']} LV above Lv.{_figure(one['bonusFrom'])}" if raised else None),
            })
        return out

    def module_keys(self) -> dict[str, Any]:
        """The keys ``Module:CoralReef`` reads until its tables are drawn from ``_tables``."""
        source = self.source
        return {"fish": _fish(source), "kid": _kid(source), "dancing": _dancing(source), "corals": _corals(source)}
