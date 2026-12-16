"""TournamentDivisionPoints."""

from __future__ import annotations

from idleonwikibot.models.plumbing.server.server_documents import TournamentReading
from idleonwikibot.models.plumbing.server.tournament_division_points import (
    TournamentDivisionPoints,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.section import Section
from idleonwikibot.repos.plumbing.server.tournament_shop_item_repo import TOURNAMENT


class TournamentDivisionPointsRepo(Repository[TournamentDivisionPoints]):
    """Each open division's points when the server was last read for this build, keyed by its place."""

    reading = Section(TournamentReading, TOURNAMENT, one=True)
    place = Place("Server")

    def build(self) -> None:
        reading = self.reading
        for index, points in enumerate(reading.fields.division_points):
            self.add(str(index), TournamentDivisionPoints(index=index, points=points, taken=reading.taken))
