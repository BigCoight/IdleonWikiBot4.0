"""TournamentSeason."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count


class TournamentSeason(Model):
    """One tournament season the history recorded.

    The server sends a season's number (``tgt_season``) and its end
    (``tgt_EoS``), never its start. **A season starts at the previous
    season's end**, so a season whose predecessor was never recorded has no
    start.
    """

    #: The season's number.
    season: Count
    #: When the season ends, UTC, ISO 8601.
    end: str
    #: When the season started, UTC, ISO 8601: the previous season's end, where recorded.
    start: str | None = None
    #: The first shop day the history recorded the season on.
    first_day: Count
    #: The last shop day the history recorded the season on.
    last_day: Count
    #: The points each open division needs, from the lowest, as last recorded
    #: (``getTournamentDivReqs``, the document's ``R``).
    division_points: list[int]
