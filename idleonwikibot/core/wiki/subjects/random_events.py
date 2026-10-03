"""``Module:RandomEvents/data.json``: each random event's boss and unique drops.

`RandomEventRewardRepo` holds every unique drop: the event (its place in the
game's list), the event's boss and the drop's 1-in odds. Grouped here by event,
in the game's order, with the boss and the items by name. The events' names and
their task lines are the wiki's own, on Data:Random Events Notes.
"""

from __future__ import annotations

import json
from typing import Any

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects.shared import JSON_MODEL, NOTICE, DataPage
from idleonwikibot.repos.enemy.monster_repo import MonsterRepo
from idleonwikibot.repos.misc.random_event_reward_repo import RandomEventRewardRepo


def _events(source: Source) -> list[dict[str, Any]]:
    monsters = source.repo(MonsterRepo)
    events: dict[int, dict[str, Any]] = {}
    for one in source.repo(RandomEventRewardRepo).as_list:
        boss = monsters.get(str(one.boss))
        event = events.setdefault(int(one.event), {
            "event": int(one.event) + 1,
            "boss": str(boss.name).replace("_", " ") if boss is not None else str(one.boss),
            "rewards": [],
        })
        event["rewards"].append({"item": source.item_name(str(one.item)), "chance": 1 / one.one_in})
    return [events[at] for at in sorted(events)]


def random_events_data(source: Source, version: str) -> DataPage:
    """Each random event's boss and unique drops, in the game's order."""
    payload = {
        "_generated": {"by": "IdleonWikiBot", "from": version, "notice": NOTICE},
        "events": _events(source),
    }
    return DataPage(
        title="Module:RandomEvents/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="RandomEvents-data.json",
    )
