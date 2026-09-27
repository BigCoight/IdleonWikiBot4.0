"""``Module:Caverns/data.json``: every Caverns section, on one page."""

from __future__ import annotations

import json

from idleonwikibot.core.wiki.data_pages import JSON_MODEL, NOTICE, DataPage
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects.caverns.villagers import MOST_LEVEL, villager_rows


def caverns_data(source: Source, version: str) -> DataPage:
    """The Caverns' data page, a key per section.

    ``villagers``: the EXP each villager's levels take, levels 2 to
    ``MOST_LEVEL``.
    """
    del source
    villagers = villager_rows()
    payload = {
        "_generated": {
            "by": "IdleonWikiBot",
            "from": version,
            "notice": NOTICE,
            "villagers": len(villagers),
            "villagerMostLevel": MOST_LEVEL,
        },
        "villagers": villagers,
    }
    return DataPage(
        title="Module:Caverns/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="Caverns-data.json",
    )
