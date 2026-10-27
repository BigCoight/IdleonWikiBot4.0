"""TournamentRaidLineup."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count


class TournamentRaidLineup(Model):
    """One run of the same companion in a raid difficulty's roster, on one raid day.

    The roster is ``getRaidLineupList()``: the tournament document's ``RL``,
    one packed string per difficulty, ``companion,plus;...`` in the order the
    server sends them (the screen sorts its own list). A run is that many entries in a row with the same
    companion and the same ``plus``; the runs in order rebuild the roster.
    """

    #: The difficulty, from 0 (the first the screen lists).
    difficulty: Count
    #: The run's place in the roster, from 1.
    order: Count
    #: The companion's row in ``CompanionDB``.
    companion: Count
    #: The companion's ``CompanionDB`` id, where that row exists.
    companion_id: str | None = None
    #: Whether it is the companion's upgraded (``+``) copy.
    plus: bool
    #: How many entries in a row the run holds.
    count: Count
    #: The server's raid day, ``RD``.
    raid_day: Count | None = None
    #: The server's shop day, ``S``, the reading belongs to.
    shop_day: Count | None = None
    #: When the server was read, UTC.
    taken: str

    class Meta:
        hide = ("companion_id", "order")


class TournamentRaidLineupHistory(TournamentRaidLineup):
    """One roster run on one recorded day; see :class:`TournamentRaidLineup`."""
