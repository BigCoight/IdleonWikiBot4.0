"""``Module:Summoning/data.json``: Summoning's upgrades.

- **Upgrades** (`SummonUpgradeRepo`): each upgrade in its essence colour, in the
  game's order within the colour, with its text, amount per level, cost and
  highest level (``None`` where the game's 9999 stands for no highest level).
"""

from __future__ import annotations

import json
from typing import Any

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects.shared import JSON_MODEL, NOTICE, DataPage
from idleonwikibot.models.types import GameText
from idleonwikibot.repos.world6.summon_upgrade_repo import SummonUpgradeRepo

#: The game's highest level for an upgrade that has none.
NO_HIGHEST_LEVEL = 9999


def said(text: object) -> str:
    """The game's text with its underscores made spaces."""
    raw = text.raw if isinstance(text, GameText) else str(text)
    return raw.replace("_", " ")


def summoning_data(source: Source, version: str) -> DataPage:
    """Summoning's upgrades."""
    upgrades: list[dict[str, Any]] = [
        {
            "colour": one.colour,
            "name": said(one.name),
            "text": said(one.bonus),
            "perLevel": one.bonus_quantity,
            "cost": one.cost,
            "costExponent": one.cost_exponent,
            "maxLevel": None if one.max_level == NO_HIGHEST_LEVEL else one.max_level,
        }
        # The ordered view: two colours each have an upgrade named Another Slot.
        for one in source.repo(SummonUpgradeRepo).as_list
    ]
    payload = {
        "_generated": {"by": "IdleonWikiBot", "from": version, "notice": NOTICE},
        "upgrades": upgrades,
    }
    return DataPage(
        title="Module:Summoning/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="Summoning-data.json",
    )
