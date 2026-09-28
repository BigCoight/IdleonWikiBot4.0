"""``Module:Orion/data.json``: Orion's feather upgrades.

`OrionUpgradeRepo` holds the nine upgrades in the order the game lists them,
each with the feathers it needs to unlock and the game's text, marks and all.
"""

from __future__ import annotations

import json

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects.shared import JSON_MODEL, NOTICE, DataPage
from idleonwikibot.models.types import GameText
from idleonwikibot.repos.world7.orion_upgrade_repo import OrionUpgradeRepo


def said(text: object) -> str:
    """The game's text with its underscores made spaces."""
    raw = text.raw if isinstance(text, GameText) else str(text)
    return raw.replace("_", " ")


def orion_data(source: Source, version: str) -> DataPage:
    """Orion's upgrades."""
    payload = {
        "_generated": {"by": "IdleonWikiBot", "from": version, "notice": NOTICE},
        "upgrades": [
            {
                "key": key,
                "name": said(one.name),
                "text": said(one.description),
                "perLevel": one.x2,
                "cost": one.cost,
                "costExponent": one.cost_exponent,
                "unlock": one.unlock,
            }
            for key, one in source.repo(OrionUpgradeRepo).items()
        ],
    }
    return DataPage(
        title="Module:Orion/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="Orion-data.json",
    )
