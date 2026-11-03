"""``Module:RandomEvents/data.json``: each random event's boss and unique drops.

`RandomEventRewardRepo` holds every unique drop: the event (its place in the
game's list), the event's boss and the drop's 1-in odds. Grouped here by event,
in the game's order, with the boss and the items by name. The events' names and
their task lines are the wiki's own, on Data:Random Events Notes. The boss's
dungeon credits and flurbos are its own ``MonsterDrops`` rows for the two
items the game lists as the ones held to use (``RANDOlist``): the chance a kill
drops one, before drop rate and quantity.

The keys the unconverted ``Module:RandomEvents`` reads (events) are published
beside the declared table until nothing reads them.
"""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.wiki.rule_notation import RuleNotation
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Subject, Table, Values
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.enemies.monster_repo import MonsterRepo
from idleonwikibot.repos.general.random_events.random_event_reward_repo import (
    RandomEventRewardRepo,
)
from idleonwikibot.repos.world_1.dungeons.dungeon_currency_multiplier_repo import (
    DungeonCurrencyMultiplierRepo,
)


def _events(source: Source) -> list[dict[str, Any]]:
    monsters = source.repo(MonsterRepo)
    events: dict[int, dict[str, Any]] = {}
    for one in source.repo(RandomEventRewardRepo).as_list:
        boss = monsters.get(str(one.boss))
        event = events.setdefault(int(one.event), {
            "event": int(one.event) + 1,
            "boss": str(boss.name).replace("_", " ") if boss is not None else str(one.boss),
            "rewards": [],
            "credit_chance": one.credit_chance, "credit_quantity": one.credit_quantity,
            "flurbo_chance": one.flurbo_chance, "flurbo_quantity": one.flurbo_quantity,
        })
        event["rewards"].append({"item": source.item_name(str(one.item)), "chance": 1 / one.one_in})
    return [events[at] for at in sorted(events)]


class RandomEvents(Subject):
    """Each random event's boss and unique drops, in the game's order."""

    place = Place("Random Events")

    # An event's name is the wiki's (a note's event=): its picture is named after
    # it, the boss's name where no note gives one. A note's task= fills the task.
    events = Table("event_rows", key="event", files={"picture_file": "RE - {boss}.png"})
    multipliers = Values(DungeonCurrencyMultiplierRepo, key="item", row=RuleNotation)

    def event_rows(self) -> list[dict[str, Any]]:
        return _events(self.source)
