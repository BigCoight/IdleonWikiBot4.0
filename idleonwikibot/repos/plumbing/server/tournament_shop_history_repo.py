"""TournamentShopHistory."""

from __future__ import annotations

from idleonwikibot.models.plumbing.server.server_documents import TournamentDay
from idleonwikibot.models.plumbing.server.tournament_shop_history import (
    TournamentShopHistory,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import Section
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.plumbing.server.tournament_shop_item_repo import companion_ids

#: The section the server pass writes the recorded days as.
HISTORY = "_server_tournament_history"


class TournamentShopHistoryRepo(Repository[TournamentShopHistory]):
    """Every companion the tournament shop offered on a recorded day.

    Keyed ``day:companionId``, so a companion is one row per day. A day that
    was never recorded has no rows, and so is not a day the shop was empty.
    """

    sections = ("CompanionDB",)
    days = Section(TournamentDay, HISTORY, entry="days")
    place = Place("Server")

    def build(self) -> None:
        companions = companion_ids(self.version)
        for line in self.days.values():
            for index, base, price in line.shop:
                known = companions.get(index)
                if known is None:
                    self.version.problem(
                        f"{HISTORY} day {line.day}: no CompanionDB row {index!r}"
                    )
                companion_id = known or str(index)
                self.add(
                    f"{line.day}:{companion_id}",
                    TournamentShopHistory(
                        shop_day=line.day,
                        companion=index,
                        companion_id=known,
                        base_price=base,
                        price=price,
                        discounted=price < base,
                        taken=line.at,
                        updated=line.upd,
                    ),
                )
