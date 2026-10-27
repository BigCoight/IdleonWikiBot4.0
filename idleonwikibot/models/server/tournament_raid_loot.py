"""TournamentRaidLoot."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count


class TournamentRaidLoot(Model):
    """One companion a raid difficulty can reward, and its odds, on one raid day.

    An entry of ``getRaidRewards()``: the tournament document's ``RR``, one
    packed string per difficulty, ``companion,oneInN;...``. The screen draws
    each as ``1 in N``. **The server sets the loot by day.**
    """

    #: The difficulty, from 0 (the first the screen lists).
    difficulty: Count
    #: The companion's row in ``CompanionDB``.
    companion: Count
    #: The companion's ``CompanionDB`` id, where that row exists.
    companion_id: str | None = None
    #: The ``N`` of the ``1 in N`` chance a win rewards it.
    one_in: Count
    #: The server's raid day, ``RD``.
    raid_day: Count | None = None
    #: The server's shop day, ``S``, the reading belongs to.
    shop_day: Count | None = None
    #: When the server was read, UTC.
    taken: str

    class Meta:
        hide = ("companion_id",)


class TournamentRaidLootHistory(TournamentRaidLoot):
    """One raid reward on one recorded day; see :class:`TournamentRaidLoot`."""
