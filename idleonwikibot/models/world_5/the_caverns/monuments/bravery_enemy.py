"""The Bravery monument's foes and its story's lines."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, DisplayText, shipped
from idleonwikibot.models.world_5.the_caverns.monuments.bravery_overflow_name import (
    BraveryOverflowName,
)


class BraveryEnemy(Model):
    """The foe a Bravery wave sends, and what it says.

    ``HolesInfo``'s ``Bravery_EnemyName`` names the foe of each wave and ``BraveryEnemyLines`` holds its line.
    The line list is one longer than the names: past the names the game computes a foe's name in code
    (``;]_BORED_GAMER_`` and a number).
    """

    #: The wave, from 0.
    wave: Count
    line: DisplayText
    #: None where the game computes the name.
    name: DisplayText | None = None

    class Meta:
        match_on = "wave"

    def foe(self, overflow: BraveryOverflowName | None, named: int) -> str:
        """The foe's name as the game ships it: its own, else the one the overflow rule gives the wave past the
        ``named`` names (blank where that rule was not read)."""
        if self.name is not None:
            return shipped(self.name)
        return "" if overflow is None else overflow.name(self.wave + 1 - named)

    def render(self) -> str:
        return str(self.name)


class BraveryFoeLine(Model):
    """A Bravery foe as the story names it, and its line."""

    foe: DisplayText
    line: DisplayText


class BraveryScript(Model):
    """The Bravery monument's foes and their lines, and the lines said when a run is lost (``BraveryDefeatLines``,
    ``randomInt(0, 9)``) or fled (``BraveryFledLines``, ``randomInt(0, 18)``: the twentieth is never drawn)."""

    foes: list[BraveryFoeLine]
    defeat: list[DisplayText]
    fled: list[DisplayText]

    def render(self) -> str:
        return f"{len(self.foes)} foes, {len(self.defeat)} defeat lines, {len(self.fled)} fled lines"
