"""LegendTalent."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.columns import column
from idleonwikibot.models._core.common.level_curve import BonusCurved, LevelCurve
from idleonwikibot.models._core.term_row import WordsInDescription
from idleonwikibot.models._core.types import Count, DisplayText, MaybeNumeric


class LegendTalent(BonusCurved, WordsInDescription):
    """One row of the game's LegendTalents data."""

    name: DisplayText = column(0)
    max_level: Count = column(1)
    bonus_value: MaybeNumeric = column(2)
    #: Unread: nothing in the game reads column 3, which is `filler` in all 50 rows.
    unread_column_3: DisplayText = column(3, asked=True)
    bonus: DisplayText = column(4)
    description: DisplayText = column(5)
    #: The talent's place in the Legend Talents screen, ``Spelunky[26]``: the
    #: screen lists them in that order, ten to a tier.
    position: Count | None = None
    #: The Menagerie unlock that adds the talent; None for the talents every account has.
    menagerie_unlock: Count | None = None

    #: What the screen fills the text's ``$`` with at each level, where it
    #: computes it from the level (its fill repository); None where it reads
    #: the player's state or writes no ``$``.
    dollar_curve: LevelCurve | None = None

    class Meta:
        width = 6
        match_on = "name"
        hide = ("position",)

    def render(self) -> str:
        return str(self.name)

    #: The bonus is the level times this.
    level_times: ClassVar[str] = "bonus_value"
