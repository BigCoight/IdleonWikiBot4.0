"""TournamentDivision."""

from __future__ import annotations

from idleonwikibot.models._core.plain_values import Texts
from idleonwikibot.models.account.tournament.tournament_division import TournamentDivision
from idleonwikibot.overrides.constants import section_column
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.section import Section

#: The ``TournyStuff`` row naming the divisions, lowest first.
NAMES = section_column(13)

#: What pads the row past the divisions the game has.
PADDING = "_"


class TournamentDivisionRepo(Repository[TournamentDivision]):
    """The tournament's divisions, lowest first, keyed by name.

    ``TournyStuff[13]``: the screen names a player's division with it ("the
    best division you reach, which is currently Gold"). Which divisions a
    season opens, and the points each needs, are the server's
    (``getTournamentDivReqs``).
    """

    names = Section(Texts, "TournyStuff", entry=NAMES, one=True)
    place = Place("Tournament")

    def build(self) -> None:
        for index, name in enumerate(self.names.values):
            if name == PADDING:
                continue
            self.add(name, TournamentDivision(index=index, name=name))
