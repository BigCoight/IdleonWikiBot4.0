"""One Summoning stone: the opponents it fields and its boss."""

from __future__ import annotations

from idleonwikibot.models.base import Model
from idleonwikibot.models.types import Count, Numeric


class SummoningStone(Model):
    """A Summoning stone, from the ``summoning_stones`` code fact, ``SummonEnemies``
    and ``DeathNoteMobs``.

    Stone 0 fields the opponents from its first one on, as long as their ids
    share its stem (``Pet1``, ``Pet2`` ... ``Pet11``); stone ``k`` fields the
    monsters of ``DeathNoteMobs[k - offset]``, in that list's order. The boss of
    stone type ``t`` is the opponent the boss mode's first one plus ``t`` is, with
    ``SummonEnemies[13][t]`` and ``[14][t]`` as its damage and HP before the
    ``4000 ** round`` the game raises them by (``0.8 *`` and ``2 *`` the base).
    """

    #: The stone, from 0 (``_GenINFO[146]`` on the summoning screen).
    stone: Count
    #: Its opponents, as positions in `SummonEnemies` (`SummoningBattle.index`).
    opponents: list[int] = []
    #: Its boss, as a position in `SummonEnemies`, or ``None``.
    boss: Count | None = None
    boss_damage: Numeric | None = None
    boss_hp: Numeric | None = None

    class Meta:
        match_on = "stone"

    def render(self) -> str:
        return f"Stone {self.stone} ({len(self.opponents)} opponents)"
