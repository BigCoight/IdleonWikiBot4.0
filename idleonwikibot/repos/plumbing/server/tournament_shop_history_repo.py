"""TournamentShopHistory."""

from __future__ import annotations

from idleonwikibot.models.plumbing.server.tournament_shop_history import (
    TournamentShopHistory,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place

#: The section the server pass writes the recorded days as.
HISTORY = "_server_tournament_history"


class TournamentShopHistoryRepo(Repository[TournamentShopHistory]):
    """Every companion the tournament shop offered on a recorded day.

    Keyed ``day:companionId``, so a companion is one row per day. A day that
    was never recorded has no rows, and so is not a day the shop was empty.
    """

    sections = (HISTORY, "CompanionDB")
    place = Place("Server")

    def build(self) -> None:
        companions = self.section("CompanionDB")
        for line in self.section(HISTORY)["days"]:
            for index, base, price in line["shop"]:
                known = 0 <= index < len(companions)
                if not known:
                    self.version.problem(
                        f"{HISTORY} day {line['day']}: no CompanionDB row {index!r}"
                    )
                companion_id = str(companions[index][0]) if known else str(index)
                self.add(
                    f"{line['day']}:{companion_id}",
                    TournamentShopHistory(
                        shop_day=line["day"],
                        companion=index,
                        companion_id=companion_id if known else None,
                        base_price=base,
                        price=price,
                        discounted=price < base,
                        taken=line["at"],
                        updated=line.get("upd"),
                    ),
                )
