"""``Module:Grimoire/data.json``: the Death Bringer's Grimoire upgrades.

- **Upgrades** (`GrimoireUpgradeRepo`): each upgrade in the game's order, with its
  text, amount per level, the upgrades it needs bought first, and its highest
  level (``None`` where the game's 999999 stands for no highest level).
"""

from __future__ import annotations

import json

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects.shared import JSON_MODEL, NOTICE, DataPage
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


#: The items the upgrades are bought with: ``Bone<cost type>``.
COST_ITEM = "Bone"


def cost_item(items: ItemRepo, cost_type: float) -> dict[str, str]:
    """The bone an upgrade costs: its item id and the game's name for it."""
    item_id = f"{COST_ITEM}{int(cost_type)}"
    item = items.get(item_id)
    return {"id": item_id, "name": said(item.display_name) if item is not None else item_id}


def grimoire_data(source: Source, version: str) -> DataPage:
    """The Grimoire's upgrades."""
    items = source.repo(ItemRepo)
    payload = {
        "_generated": {"by": "IdleonWikiBot", "from": version, "notice": NOTICE},
        "upgrades": [
            {
                "name": said(one.name),
                "text": said(one.description),
                "cost": cost_item(items, one.cost_type),
                "perLevel": one.value,
                "requires": one.unlock_requirement,
                "maxLevel": None if one.max_level == NO_HIGHEST_LEVEL else one.max_level,
            }
            for one in source.repo(GrimoireUpgradeRepo).as_list
            if isinstance(one, GrimoireUpgrade)
        ],
    }
    return DataPage(
        title="Module:Grimoire/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="Grimoire-data.json",
    )
