"""``Module:RandomEvents/data.json``: each random event's boss and unique drops.

`RandomEventRewardRepo` holds every unique drop: the event (its place in the
game's list), the event's boss and the drop's 1-in odds. Grouped here by event,
in the game's order, with the boss and the items by name. The events' names and
their task lines are the wiki's own, on Data:Random Events Notes.

The keys the unconverted ``Module:RandomEvents`` reads (events) are published
beside the declared table until nothing reads them.
"""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.wiki import columns as col
from idleonwikibot.core.wiki.columns import Noted
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Subject, Table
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


class RandomEvents(Subject):
    """Each random event's boss and unique drops, in the game's order."""

    # An event's name is the wiki's (a note's event=): its picture is named after
    # it, the boss's name where no note gives one. A note's task= fills the task.
    events = Table(
        "event_rows", key="event", caption="Possible Events",
        columns=[
            col.picture("Event", file="RE - {boss}.png", id="picture", noted=Noted("event", format="RE - {}.png"),
                        params=Noted("event")),
            col.list_of("Unique Rewards", "rewards", col.item(field="item", then=[
                col.chance(field="chance", before=" (", after=")")]), id="rewards", sep=", "),
            col.note("Task", id="task"),
        ],
    )

    def event_rows(self) -> list[dict[str, Any]]:
        return _events(self.source)

    def module_keys(self) -> dict[str, Any]:
        """The keys ``Module:RandomEvents`` reads until its table is drawn from ``_tables``."""
        return {"events": _events(self.source)}
