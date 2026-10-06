"""``Module:SaltLick/data.json``: the Salt Lick's upgrades.

`SaltLickRepo` holds each upgrade: its text, the material it costs (the
screen's own column, two upgrades to each refinery salt), its base cost, its
cost growth, its bonus per level and its most levels. **A level costs
``floor(base * growth ** level)``** (the Salt Lick screen's own rule, drawn
inline rather than in a code block, so no rules fact runs it): ``costFormula``
writes it on ``L`` in the calculator gadget's language, and ``totalCost`` is
that summed over every level.

The table draws each upgrade's text, its material, the cost of every level
(or, typed a level, what it costs), its bonus a level and at the most, and
its most levels. ``upgrades``, each upgrade's text and total cost, is
published beside it for ``Module:ItemUsedIn``, which writes a material's
quantity on every item page from it.
"""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.wiki import columns as col
from idleonwikibot.core.wiki.columns import Field
from idleonwikibot.core.wiki.cost_formula import check, number, total
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Subject, Table
from idleonwikibot.repos.world3.salt_lick_repo import SaltLickRepo


def cost_formula(base: float, growth: float) -> str:
    """The cost of the next level at level ``L``: the screen's ``floor(base * growth^L)``."""
    return check(f"floor({number(base)} * pow({number(growth)}, L))")


def _upgrades(source: Source) -> list[dict[str, Any]]:
    out = []
    for one in source.repo(SaltLickRepo).as_list:
        base, growth, most = float(one.base_cost), float(one.cost_inc), int(one.max_level)
        out.append({
            "text": str(one.desc), "material": source.item_name(str(one.item)),
            "perLevel": one.base_bonus, "maxLevel": most, "baseCost": base, "costGrowth": growth,
            "costFormula": cost_formula(base, growth),
            "totalCost": total(cost_formula(base, growth), 0, most),
        })
    return out


class SaltLick(Subject):
    """The Salt Lick's upgrades, in the game's order."""

    upgrades = Table(
        "upgrade_rows", key="position", caption="Salt Lick Upgrades", max_level="max_level", classes="Building",
        columns=[
            col.text("Description", "text", fill={"{": col.per_level(field="per_level")}),
            col.item("Material", "material"),
            # Typed a level, the salt it costs: the formula; else the cost of every level.
            col.costs("Total Cost", id="cost", formula="cost_formula", max="max_level", unit=Field("cost_unit"),
                      today=col.amount(field="total_cost")),
            # The bonus's unit is the game's text's: "+{%" is a percentage.
            col.per_level("Bonus", "per_level", id="bonus", before="+", after=Field("unit"), under=[
                col.number(field="max_bonus", format="%.10g", before="+", after=Field("max_after")),
            ]),
            col.amount("Max Level", "max_level", id="max"),
        ],
    )

    def upgrade_rows(self) -> list[dict[str, Any]]:
        out = []
        for one in _upgrades(self.source):
            unit = "%" if "{%" in one["text"] else ""
            out.append({
                "text": one["text"], "material": one["material"], "per_level": one["perLevel"],
                "max_level": one["maxLevel"], "cost_formula": one["costFormula"], "total_cost": one["totalCost"],
                "cost_unit": "x " + one["material"], "unit": unit,
                "max_bonus": float(one["perLevel"]) * one["maxLevel"], "max_after": unit + " Max",
            })
        return out

    def module_keys(self) -> dict[str, Any]:
        """The keys ``Module:ItemUsedIn`` reads: each upgrade's text and total cost, by the game's text."""
        return {"upgrades": _upgrades(self.source)}
