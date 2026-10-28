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
highest level.
"""

from __future__ import annotations

import re
from typing import Any

from idleonwikibot.core.wiki.rule_formula import CostRead
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Subject, Table
from idleonwikibot.facts.world_6.summoning.summoning_cost_rules import SUMMONING_COSTS
from idleonwikibot.models._core.tiered_upgrade import GrimoireUpgrade
from idleonwikibot.models._core.types import spaced
from idleonwikibot.overrides.constants.world_6.grimoire import NO_HIGHEST_LEVEL
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.items.item_repo import ItemRepo
from idleonwikibot.repos.world_6.grimoire.grimoire_upgrade_repo import GrimoireUpgradeRepo
from idleonwikibot.subjects._core.shared import cost_item

#: The game's highest level for an upgrade that has none.


#: ``GrimoireUpgCost``'s price for the upgrade at ``position``: ``3 × STEP^position``
#: times the level's own price, whose growth is the table's plus ``GROWTH_ADD``.
COST = CostRead(SUMMONING_COSTS, "GrimoireUpgCost", "Grimoire[Math.round(t)]")

#: The masterclass discounts ``GrimoireUpgCost`` multiplies by, at none.
NO_DISCOUNTS: dict[str, object] = {
    'Summoning("First3MC_CostRedux",0,0)': 1,
    'Summoning("AllMasterclassCostRedux",0,0)': 1,
}


def cost_formula(source: Source, position: int, one: GrimoireUpgrade) -> str:
    """The cost of the next level at level ``L``, before discounts: ``GrimoireUpgCost``."""
    row = {position: {1: float(one.base_cost), 2: float(one.cost_scaling)}}
    return COST.price(source, [position, 0], {**NO_DISCOUNTS, "CustomLists": {"h": {"GrimoireUpg": row}}}).formula


#: The items the upgrades are bought with: ``Bone<cost type>``.
COST_ITEM = "Bone"


def _upgrades(source: Source) -> list[dict[str, Any]]:
    items = source.repo(ItemRepo)
    return [
        {
            "name": spaced(one.name),
            "text": spaced(one.description),
            "cost": cost_item(items, COST_ITEM, one.cost_type),
            "perLevel": one.value,
            "requires": one.unlock_requirement,
            "maxLevel": None if one.max_level == NO_HIGHEST_LEVEL else one.max_level,
            "costFormula": cost_formula(source, position, one),
        }
        for position, one in enumerate(source.repo(GrimoireUpgradeRepo).as_list)
        if isinstance(one, GrimoireUpgrade)
    ]


class Grimoire(Subject):
    """The Grimoire's upgrades."""

    place = Place("Grimoire")

    upgrades = Table("upgrade_rows", key="name", files={"image_file": "GrimoireUpg{number}.png"})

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
