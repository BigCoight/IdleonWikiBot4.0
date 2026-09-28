"""``Module:Poppy/data.json``: Poppy's fish pond upgrades and her Tar Pit's.

`PoppyUpgradeRepo` holds twenty upgrades in the order the game lists them: the
pond's twelve, then the Tar Pit's eight. Each keeps the game's text, marks and
all, and the amount per level its `{` stands for.
"""

from __future__ import annotations

import json
from typing import Any

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects.shared import JSON_MODEL, NOTICE, DataPage
from idleonwikibot.models.types import GameText
from idleonwikibot.repos.world7.poppy_upgrade_repo import PoppyUpgradeRepo

#: How many of the upgrades are the pond's; the rest are the Tar Pit's.
POND_UPGRADES = 12


def said(text: object) -> str:
    """The game's text with its underscores made spaces."""
    raw = text.raw if isinstance(text, GameText) else str(text)
    return raw.replace("_", " ")


def poppy_data(source: Source, version: str) -> DataPage:
    """Poppy's upgrades: the pond's and the Tar Pit's."""
    rows: list[dict[str, Any]] = [
        {
            "key": key,
            "name": said(one.name),
            "text": said(one.description),
            "perLevel": one.x2,
            "cost": one.cost,
            "costExponent": one.cost_exponent,
            "unlock": one.unlock,
        }
        for key, one in source.repo(PoppyUpgradeRepo).items()
    ]
    payload = {
        "_generated": {"by": "IdleonWikiBot", "from": version, "notice": NOTICE},
        "upgrades": rows[:POND_UPGRADES],
        "tarUpgrades": rows[POND_UPGRADES:],
    }
    return DataPage(
        title="Module:Poppy/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="Poppy-data.json",
    )
