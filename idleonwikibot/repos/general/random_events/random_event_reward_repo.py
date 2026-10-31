"""The unique drops of the random events' bosses."""

from __future__ import annotations

from idleonwikibot.models._core.plain_values import FiguresByKey, whole_of
from idleonwikibot.models.general.random_events.random_event_reward import (
    RandomEventReward,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.section import Section
from idleonwikibot.repos.plumbing.game_lists.rando_list_repo import RandoListRepo

#: The `RANDOlist` entry naming each event's boss, by its name in
#: `overrides/tables/randolist.toml`. The game reads each event's items from the
#: entry `1 + event` places after it.
BOSSES = "signature_item_bosses"


class RandomEventRewardRepo(Repository[RandomEventReward]):
    """`RandoMap` joined to `RANDOlist[81..86]`, keyed by item id.

    The event's items come from `RANDOlist`, counted from its boss list the
    way the game counts them, and each item's odds from `RandoMap`. An item in
    one table and not the other is reported: an item with no odds never drops,
    and odds with no event belong to nothing a player meets.
    """

    randolist: RandoListRepo
    odds_of = Section(FiguresByKey, "RandoMap", one=True)
    place = Place("Random Events")

    def build(self) -> None:
        odds = self.odds_of.values
        bosses = self.randolist.require(BOSSES)
        seen: set[str] = set()
        for event, boss in enumerate(bosses.elements):
            where = bosses.index + 1 + event
            if where >= len(self.randolist):
                self.version.problem(
                    f"RANDOlist has no entry {where} for event {event} ({boss})"
                )
                continue
            for item in self.randolist.at(where).elements:
                seen.add(item)
                if item not in odds:
                    self.version.problem(
                        f"RANDOlist[{where}] names {item!r}, which RandoMap gives "
                        f"no odds"
                    )
                    continue
                try:
                    entry = RandomEventReward(
                        item=item, one_in=whole_of(odds[item]), event=event, boss=boss
                    )
                except ValueError as error:
                    self.version.problem(f"RandoMap[{item!r}]: {error}")
                    continue
                self.add(item, entry)
        for item in sorted(set(odds) - seen):
            self.version.problem(
                f"RandoMap gives odds for {item!r}, which no random event drops"
            )
