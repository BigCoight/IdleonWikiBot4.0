"""``Module:Grimoire/data.json``: the Death Bringer's Grimoire upgrades.

- **Upgrades** (`GrimoireUpgradeRepo`): each upgrade in the game's order, with its
  text, amount per level, the upgrades it needs bought first, its highest
  level (``None`` where the game's 999999 stands for no highest level), and the
  cost of a level in bones as a formula on ``L`` (``costFormula``, in the
  calculator gadget's language): the game's ``GrimoireUpgCost``,
  ``3 × 1.05^position × (L + (base + L) × (growth + 0.01)^L)``, before the
  player's masterclass discounts.

The table draws each upgrade's picture, name, bonus (the game's text without
its running totals), the bone it costs, the upgrade it needs first and its
highest level. The keys the unconverted ``Module:Grimoire`` reads (upgrades)
are published beside the declared table until nothing reads them.
"""

from __future__ import annotations

import re
from typing import Any

from idleonwikibot.core.wiki import columns as col
from idleonwikibot.core.wiki.columns import Field
from idleonwikibot.core.wiki.cost_formula import level_plus
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Subject, Table
from idleonwikibot.models.misc.tiered_upgrade import GrimoireUpgrade
from idleonwikibot.models.types import GameText
from idleonwikibot.repos.item.item_repo import ItemRepo
from idleonwikibot.repos.misc.upgrades.grimoire_upgrade_repo import GrimoireUpgradeRepo

#: The game's highest level for an upgrade that has none.
NO_HIGHEST_LEVEL = 999999


def said(text: object) -> str:
    """The game's text with its underscores made spaces."""
    raw = text.raw if isinstance(text, GameText) else str(text)
    return raw.replace("_", " ")


#: ``GrimoireUpgCost``'s price for the upgrade at ``position``: ``3 × STEP^position``
#: times the level's own price, whose growth is the table's plus ``GROWTH_ADD``.
TIMES, STEP, GROWTH_ADD = 3, 1.05, 0.01


def cost_formula(position: int, one: GrimoireUpgrade) -> str:
    """The cost of the next level at level ``L``, before discounts: ``GrimoireUpgCost``."""
    return level_plus(float(one.base_cost), float(one.cost_scaling) + GROWTH_ADD, TIMES * STEP**position)


#: The items the upgrades are bought with: ``Bone<cost type>``.
COST_ITEM = "Bone"


def cost_item(items: ItemRepo, cost_type: float) -> dict[str, str]:
    """The bone an upgrade costs: its item id and the game's name for it."""
    item_id = f"{COST_ITEM}{int(cost_type)}"
    item = items.get(item_id)
    return {"id": item_id, "name": said(item.display_name) if item is not None else item_id}


def _upgrades(source: Source) -> list[dict[str, Any]]:
    items = source.repo(ItemRepo)
    return [
        {
            "name": said(one.name),
            "text": said(one.description),
            "cost": cost_item(items, one.cost_type),
            "perLevel": one.value,
            "requires": one.unlock_requirement,
            "maxLevel": None if one.max_level == NO_HIGHEST_LEVEL else one.max_level,
            "costFormula": cost_formula(position, one),
        }
        for position, one in enumerate(source.repo(GrimoireUpgradeRepo).as_list)
        if isinstance(one, GrimoireUpgrade)
    ]


class Grimoire(Subject):
    """The Grimoire's upgrades."""

    upgrades = Table(
        "upgrade_rows", key="name", caption="All Grimoire upgrades", max_level="max_level",
        columns=[
            col.picture("Image", file="GrimoireUpg{number}.png", id="image"),
            col.plain("Name", "shown", id="name"),
            # } is the bonus as a multiplier.
            col.text("Bonus", "text", id="bonus", without_totals=True, fill={
                "{": col.per_level(field="per_level"),
                "}": col.per_level(field="per_level", scale=0.01, before="(1 + ", after=")"),
            }),
            # Typed a level, the bones it costs: the formula, before discounts.
            col.costs("Bone Type", id="bone", formula="cost_formula", max="max_level", unit=Field("cost_unit"),
                      note="Before discounts.",
                      today=col.template(None, "Icons", "{cost_icon}", id="bone_icon", text="{cost_name}")),
            col.amount("Upg To Unlock", "requires"),
            col.amount("Max level", "max_level", id="max", empty=""),
            col.note("Notes"),
        ],
    )

    def upgrade_rows(self) -> list[dict[str, Any]]:
        out = []
        for at, one in enumerate(_upgrades(self.source)):
            out.append({
                "number": at, "name": one["name"],
                # The game marks a name with (#) where its screen shows a count.
                "shown": re.sub(r"\s*\(#\)", "", one["name"]),
                # "Target: $" names the player's current target.
                "text": re.sub(r"\s*Target:\s*\$", "", one["text"]),
                "per_level": one["perLevel"], "requires": one["requires"], "max_level": one["maxLevel"],
                "cost_formula": one["costFormula"], "cost_unit": "x " + one["cost"]["name"],
                "cost_icon": one["cost"]["id"].lower(), "cost_name": one["cost"]["name"],
            })
        return out

    def module_keys(self) -> dict[str, Any]:
        """The keys ``Module:Grimoire`` reads until its table is drawn from ``_tables``."""
        return {"upgrades": _upgrades(self.source)}
