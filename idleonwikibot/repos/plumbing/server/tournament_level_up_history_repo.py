"""TournamentLevelUpHistory."""

from __future__ import annotations

from idleonwikibot.models.plumbing.server.tournament_level_up_history import (
    TournamentLevelUpHistory,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.plumbing.server.tournament_shop_history_repo import HISTORY


class TournamentLevelUpHistoryRepo(Repository[TournamentLevelUpHistory]):
    """Every companion level-up Pet Mart+ offered on a recorded day.

    Keyed ``day:companionId``, so a companion is one row per day. A day whose
    level-up columns disagreed in length was recorded with none, as the game
    shows none.
    """

    sections = (HISTORY, "CompanionDB")
    place = Place("Server")

    def build(self) -> None:
        companions = self.section("CompanionDB")
        for line in self.section(HISTORY)["days"]:
            for index, base, price in line.get("lvl") or []:
                known = 0 <= index < len(companions)
                if not known:
                    self.version.problem(
                        f"{HISTORY} day {line['day']}: no CompanionDB row {index!r}"
                    )
                companion_id = str(companions[index][0]) if known else str(index)
                self.add(
                    f"{line['day']}:{companion_id}",
                    TournamentLevelUpHistory(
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
