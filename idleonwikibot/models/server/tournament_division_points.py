"""TournamentDivisionPoints."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count


class TournamentDivisionPoints(Model):
    """The points one open division needs, when the server was last read.

    An entry of ``getTournamentDivReqs()``, the document's ``R``: the screen
    puts a player in the highest division whose points they hold. **The
    server sets them per season**, and opens only as many divisions as it
    lists.
    """

    #: The division's place, from 0 for the lowest (``TournyStuff[13]``).
    index: Count
    #: The tournament points it needs.
    points: Count
    #: When the server was read, UTC.
    taken: str

    class Meta:
        hide = ("index",)
