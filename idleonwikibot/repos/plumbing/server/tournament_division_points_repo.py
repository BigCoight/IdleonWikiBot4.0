"""TournamentDivisionPoints."""

from __future__ import annotations

from idleonwikibot.models.plumbing.server.tournament_division_points import (
    TournamentDivisionPoints,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.plumbing.server.tournament_shop_item_repo import TOURNAMENT


class TournamentDivisionPointsRepo(Repository[TournamentDivisionPoints]):
    """Each open division's points when the server was last read for this build, keyed by its place."""

    sections = (TOURNAMENT,)
    place = Place("Server")

    def build(self) -> None:
        payload = self.section(TOURNAMENT)
        for index, points in enumerate(payload["fields"].get("R") or []):
            self.add(str(index), TournamentDivisionPoints(index=index, points=points, taken=payload["taken"]))
