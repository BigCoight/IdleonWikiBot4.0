"""``Module:Dungeons/data.json``: the Dungeon ranks.

- **Ranks** (`DungeonRankRepo`): every rank the game ships an icon for, 1 to
  the highest, with the icon's asset name. The game holds no table of ranks.
"""

from __future__ import annotations

import json

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects.shared import JSON_MODEL, NOTICE, DataPage
from idleonwikibot.repos.dungeons.dungeon_rank_repo import DungeonRankRepo


def dungeons_data(source: Source, version: str) -> DataPage:
    """The Dungeon ranks."""
    payload = {
        "_generated": {"by": "IdleonWikiBot", "from": version, "notice": NOTICE},
        "ranks": [{"rank": one.rank, "icon": one.icon} for one in source.repo(DungeonRankRepo).as_list],
    }
    return DataPage(
        title="Module:Dungeons/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="Dungeons-data.json",
    )
