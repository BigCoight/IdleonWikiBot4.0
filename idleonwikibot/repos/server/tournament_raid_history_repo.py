"""TournamentRaidLootHistory and TournamentRaidLineupHistory, from the recorded days."""

from __future__ import annotations

from typing import Any

from idleonwikibot.models.server.tournament_raid_lineup import TournamentRaidLineupHistory
from idleonwikibot.models.server.tournament_raid_loot import TournamentRaidLootHistory
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.server.tournament_raid_repo import add_raids
from idleonwikibot.repos.server.tournament_shop_history_repo import HISTORY


def _days(repo: Repository[Any], kind: str) -> list[dict[str, Any]]:
    """Every recorded day holding ``kind``; a day recorded before the raids were kept has none."""
    return [
        {kind: line[kind], "raid_day": line.get("rd"), "shop_day": line["day"], "taken": line["at"]}
        for line in repo.section(HISTORY)["days"]
        if line.get(kind)
    ]


class TournamentRaidLootHistoryRepo(Repository[TournamentRaidLootHistory]):
    """Each raid difficulty's rewards and odds on every recorded day.

    Keyed ``day:difficulty:companionId``.
    """

    sections = (HISTORY, "CompanionDB")
    category = "Server"

    def build(self) -> None:
        for day in _days(self, "rr"):
            add_raids(self, day, "rr", TournamentRaidLootHistory, prefix=f"{day['shop_day']}:")


class TournamentRaidLineupHistoryRepo(Repository[TournamentRaidLineupHistory]):
    """Each raid difficulty's roster, as runs, on every recorded day.

    Keyed ``day:difficulty:order``.
    """

    sections = (HISTORY, "CompanionDB")
    category = "Server"

    def build(self) -> None:
        for day in _days(self, "rl"):
            add_raids(self, day, "rl", TournamentRaidLineupHistory, prefix=f"{day['shop_day']}:")
