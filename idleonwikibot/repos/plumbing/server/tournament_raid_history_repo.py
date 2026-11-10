"""TournamentRaidLootHistory and TournamentRaidLineupHistory, from the recorded days."""

from __future__ import annotations

from idleonwikibot.models.plumbing.server.server_documents import RaidDay, TournamentDay
from idleonwikibot.models.plumbing.server.tournament_raid_lineup import (
    TournamentRaidLineupHistory,
)
from idleonwikibot.models.plumbing.server.tournament_raid_loot import (
    TournamentRaidLootHistory,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.section import Section
from idleonwikibot.repos.plumbing.server.tournament_raid_repo import add_lineup, add_loot
from idleonwikibot.repos.plumbing.server.tournament_shop_history_repo import HISTORY


def raid_days(days: list[TournamentDay], loot: bool) -> list[RaidDay]:
    """Every recorded day holding raid rewards (``loot``) or rosters; a day recorded before the raids
    were kept has none."""
    found: list[RaidDay] = []
    for line in days:
        strings = line.rr if loot else line.rl
        if strings:
            found.append(RaidDay(strings=strings, raid_day=line.rd, shop_day=line.shop_day, taken=line.taken))
    return found


class TournamentRaidLootHistoryRepo(Repository[TournamentRaidLootHistory]):
    """Each raid difficulty's rewards and odds on every recorded day.

    Keyed ``day:difficulty:companionId``.
    """

    sections = ("CompanionDB",)
    days = Section(TournamentDay, HISTORY, entry="days")
    place = Place("Server")

    def build(self) -> None:
        for day in raid_days(list(self.days.values()), loot=True):
            add_loot(self, day, TournamentRaidLootHistory, prefix=f"{day.shop_day}:")


class TournamentRaidLineupHistoryRepo(Repository[TournamentRaidLineupHistory]):
    """Each raid difficulty's roster, as runs, on every recorded day.

    Keyed ``day:difficulty:order``.
    """

    sections = ("CompanionDB",)
    days = Section(TournamentDay, HISTORY, entry="days")
    place = Place("Server")

    def build(self) -> None:
        for day in raid_days(list(self.days.values()), loot=False):
            add_lineup(self, day, TournamentRaidLineupHistory, prefix=f"{day.shop_day}:")
