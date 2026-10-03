"""``Module:TheRift/data.json``: the Rift's challenges and bonuses.

- **Challenges** (`RiftLevelRepo`, `MonsterRepo`): each level's monster by name,
  its health and its task, to the level whose task cannot be done; the task's
  progress mark ``{`` is the game's.
- **Bonuses** (`RiftBonusDetailRepo`): each bonus, in the game's order, the level
  it opens at and the Rift screen's description of it, none for a bonus whose
  screen shows only the player's progress.
"""

from __future__ import annotations

import json

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects.shared import JSON_MODEL, NOTICE, DataPage
from idleonwikibot.repos.enemy.monster_repo import MonsterRepo
from idleonwikibot.repos.world4.rift_level_repo import RiftBonusDetailRepo, RiftLevelRepo


def _said(text: object) -> str:
    return str(text).replace("_", " ")


def the_rift_data(source: Source, version: str) -> DataPage:
    """The Rift's challenges and bonuses."""
    monsters = source.repo(MonsterRepo)

    def monster(key: str) -> str:
        one = monsters.get(key)
        return _said(one.name) if one is not None else key

    payload = {
        "_generated": {"by": "IdleonWikiBot", "from": version, "notice": NOTICE},
        "challenges": [
            {"level": one.level, "monster": monster(one.monster), "health": one.health, "task": _said(one.task)}
            for one in source.repo(RiftLevelRepo).as_list
        ],
        "bonuses": [
            {"bonus": one.index + 1, "name": _said(one.name), "opensAt": one.opens_at,
             "description": _said(one.description) if one.description is not None else None}
            for one in source.repo(RiftBonusDetailRepo).as_list
        ],
    }
    return DataPage(
        title="Module:TheRift/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="TheRift-data.json",
    )
