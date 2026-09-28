"""``Module:Tesseract/data.json``: the Arcane Cultist's Tesseract upgrades.

- **Upgrades** (`TesseractUpgradeRepo`): each upgrade in the game's order, with
  its text, amount per level, the upgrades it needs bought first, and its highest
  level (``None`` where the game's 999999 stands for no highest level).
"""

from __future__ import annotations

import json

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects.shared import JSON_MODEL, NOTICE, DataPage
from idleonwikibot.models.types import GameText
from idleonwikibot.repos.misc.upgrades.tesseract_upgrade_repo import TesseractUpgradeRepo

#: The game's highest level for an upgrade that has none.
NO_HIGHEST_LEVEL = 999999


def said(text: object) -> str:
    """The game's text with its underscores made spaces."""
    raw = text.raw if isinstance(text, GameText) else str(text)
    return raw.replace("_", " ")


def tesseract_data(source: Source, version: str) -> DataPage:
    """The Tesseract's upgrades."""
    payload = {
        "_generated": {"by": "IdleonWikiBot", "from": version, "notice": NOTICE},
        "upgrades": [
            {
                "name": said(one.name),
                "text": said(one.description),
                "perLevel": one.value,
                "requires": one.unlock_requirement,
                "maxLevel": None if one.max_level == NO_HIGHEST_LEVEL else one.max_level,
            }
            for one in source.repo(TesseractUpgradeRepo).as_list
        ],
    }
    return DataPage(
        title="Module:Tesseract/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="Tesseract-data.json",
    )
