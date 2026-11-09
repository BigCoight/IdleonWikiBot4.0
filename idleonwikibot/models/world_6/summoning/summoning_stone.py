"""One Summoning stone: the opponents it fields and its boss."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, Numeric


class SummoningStone(Model):
    """A Summoning stone, from the ``summoning_stones`` code fact, ``SummonEnemies``
    and ``DeathNoteMobs``.

    Stone 0 fields the opponents from its first one on, as long as their ids
    share its stem (``Pet1``, ``Pet2`` ... ``Pet11``); stone ``k`` fields the
    monsters of ``DeathNoteMobs[k - offset]``, in that list's order, up to the
    count of fights the screen gives it (9 for stone 0, the constant
    ``W7sumfightsunlocked`` for stone 7, the list's length otherwise). The boss of
    stone type ``t`` is the opponent the boss mode's first one plus ``t`` is, with
    ``SummonEnemies[13][t]`` and ``[14][t]`` as its damage and HP before the
    ``4000 ** round`` the game raises them by (``0.8 *`` and ``2 *`` the base).
    The stone's essence (the essence numbered as the stone) is drawn as one
    character of a bitmap font (the ``summoning_essence_glyphs`` code fact).
    """

    #: The stone, from 0 (``_GenINFO[146]`` on the summoning screen).
    stone: Count
    #: Its opponents, as positions in `SummonEnemies` (`SummoningBattle.index`).
    opponents: list[int] = []
    #: Its boss, as a position in `SummonEnemies`, or ``None``.
    boss: Count | None = None
    boss_damage: Numeric | None = None
    boss_hp: Numeric | None = None
    #: The font its essence's icon is drawn in, and the character; ``None`` without the fact.
    essence_font: Count | None = None
    essence_glyph: str | None = None

    class Meta:
        match_on = "stone"

    def render(self) -> str:
        return f"Stone {self.stone} ({len(self.opponents)} opponents)"
