"""Sigil."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.bonus_face import BonusFace
from idleonwikibot.models._core.columns import column
from idleonwikibot.models._core.term_row import WordsInDesc
from idleonwikibot.models._core.types import Count, DisplayText, Numeric


class AlchemySigil(Model, WordsInDesc):
    """One row of the game's SigilDesc data."""

    name: DisplayText = column(0)
    unlock_cost: Count = column(1)
    boost_cost: Count = column(2)
    unlock_bonus: Numeric = column(3)
    boost_bonus: Numeric = column(4)
    filler: DisplayText = column(5)
    desc: DisplayText = column(6)
    #: Progress needed for level 2: the game sets the sigil's level to 2 once
    #: `CauldronP2W[4][2i]` reaches it.
    level2_cost: Count | None = column(7, default=None)
    #: The bonus at level 2: `SigilDesc` column 8 is read while the level is below 2.5.
    level2_bonus: Count | None = column(8, default=None)
    #: Progress needed for level 3, read the same way as `level2_cost`.
    level3_cost: Count | None = column(9, default=None)
    #: The bonus at level 3: column 10 is read while the level is below 3.5.
    level3_bonus: Count | None = column(10, default=None)
    #: Progress needed for level 4, read the same way as `level2_cost`.
    level4_cost: Count | None = column(11, default=None)
    #: The bonus at level 4 and above: column 12.
    level4_bonus: Count | None = column(12, default=None)

    class Meta:
        width = 13
        match_on = "name"

    def render(self) -> str:
        return str(self.name)

    def bonus_face(self, slot: int | None, text: str) -> BonusFace:
        """A sigil's bonus at each of its five tiers."""
        held = [self.unlock_bonus, self.boost_bonus, self.level2_bonus, self.level3_bonus, self.level4_bonus]
        tiers = [float(one) for one in held if one is not None]
        return BonusFace(name=str(self.name), text=text, tiers=tiers if len(tiers) == len(held) else [])
