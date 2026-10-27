"""How many of a monster's drop one kill gives, on average."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Numeric


class DropCount(Model):
    """The average count ``k._customBlock_DropOdds`` gives for one kill.

    The count is drawn: none, one or two below a drop rate that makes two
    certain, and the chance times the rate, rounded, above it. The average is
    over the draw, not a sample of it.
    """

    #: The drop's own chance, ``MonsterDrops[monster][row][1]``.
    chance: Numeric
    #: The player's drop rate, ``TotalStats("Drop_Rarity")``.
    drop_rate: Numeric
    expected: Numeric

    def render(self) -> str:
        return f"{self.chance:g} at {self.drop_rate:g}: {self.expected:g}"
