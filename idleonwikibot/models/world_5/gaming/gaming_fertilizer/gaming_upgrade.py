"""GamingUpgrade."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.columns import column
from idleonwikibot.models._core.common.level_curve import BonusCurved
from idleonwikibot.models._core.term_row import WordsInDesc
from idleonwikibot.models._core.types import Count, DisplayText


class GamingUpgrade(BonusCurved, Model, WordsInDesc):
    """One GamingUpgrade row; its effect by level is ``bonus_curve``, set by the repository."""

    name: DisplayText = column(0)
    #: Unread: nothing in the game reads column 1, which is `1` in all three rows.
    unread_column_1: Count = column(1, asked=True)
    #: Unread: nothing in the game reads column 2, which is `1` in all three rows.
    unread_column_2: Count = column(2, asked=True)
    #: Unread: nothing in the game reads column 3, which is `1` in all three rows.
    unread_column_3: Count = column(3, asked=True)
    #: Unread: nothing in the game reads column 4, which is `1` in all three rows.
    unread_column_4: Count = column(4, asked=True)
    desc: DisplayText = column(5)

    class Meta:
        width = 6
        match_on = "name"

    def render(self) -> str:
        return str(self.name)
