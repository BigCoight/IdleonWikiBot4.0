"""``Module:Worship/data.json``: Worship's prayers.

- **Prayers** (`WorshipPrayerRepo`, `ItemRepo`): each prayer in the game's order, the
  soul it costs (by name) and the wave that unlocks it, its bonus and curse with
  their level-1 values, and its highest level. The game's placeholders are left
  out (the repository keys none of them).
"""

from __future__ import annotations

import json

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects.shared import JSON_MODEL, NOTICE, DataPage
from idleonwikibot.models.types import GameText
from idleonwikibot.repos.item.item_repo import ItemRepo
from idleonwikibot.repos.world3.worship_prayer_repo import WorshipPrayerRepo


def said(text: object) -> str:
    """The game's text with its underscores made spaces."""
    raw = text.raw if isinstance(text, GameText) else str(text)
    return raw.replace("_", " ")


def worship_data(source: Source, version: str) -> DataPage:
    """Worship's prayers."""
    items = source.repo(ItemRepo)

    def soul(key: str) -> str:
        one = items.get(key)
        return said(one.display_name) if one is not None else key

    payload = {
        "_generated": {"by": "IdleonWikiBot", "from": version, "notice": NOTICE},
        "prayers": [
            {
                "name": said(one.name),
                "soul": soul(one.soul),
                "wave": one.unlock_wave,
                "bonus": said(one.bonus),
                "bonusValue": one.base_quantity,
                "curse": said(one.curse),
                "curseValue": one.curse_quantity_per_level,
                "maxLevel": one.max_level,
            }
            for _key, one in source.repo(WorshipPrayerRepo).items()
        ],
    }
    return DataPage(
        title="Module:Worship/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="Worship-data.json",
    )
