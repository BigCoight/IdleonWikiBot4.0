"""``Module:DungeonItems/data.json``: the dungeons' RNG items.

- **Items** (`DungeonItemRepo`): each item in the game's order, with its rarity,
  its description and next-level text, its starting value, what a level adds,
  and its highest level.
"""

from __future__ import annotations

import json

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects.shared import JSON_MODEL, NOTICE, DataPage
from idleonwikibot.models.types import GameText
from idleonwikibot.repos.dungeons.dungeon_item_repo import DungeonItemRepo


def said(text: object) -> str:
    """The game's text with its underscores made spaces."""
    raw = text.raw if isinstance(text, GameText) else str(text)
    return raw.replace("_", " ")


def dungeon_items_data(source: Source, version: str) -> DataPage:
    """The dungeons' RNG items."""
    payload = {
        "_generated": {"by": "IdleonWikiBot", "from": version, "notice": NOTICE},
        "items": [
            {
                "name": said(one.name),
                "rarity": str(one.rarity),
                "text": said(one.description),
                "levelText": said(one.level_text),
                "base": one.base_value,
                "perLevel": one.increment,
                "maxLevel": one.max_level,
            }
            for one in source.repo(DungeonItemRepo).as_list
        ],
    }
    return DataPage(
        title="Module:DungeonItems/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="DungeonItems-data.json",
    )
