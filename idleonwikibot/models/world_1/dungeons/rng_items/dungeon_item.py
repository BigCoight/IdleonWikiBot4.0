"""Dungeon RNG items."""

from __future__ import annotations

from idleonwikibot.models._core.bonus_face import BonusFace, counted
from idleonwikibot.models._core.common.level_curve import BonusCurved, LevelCurve
from idleonwikibot.models._core.term_row import TermKey, WordsInDescription
from idleonwikibot.models._core.types import Count, DisplayText, Numeric


class DungeonItem(BonusCurved, WordsInDescription):
    """One RNG item, picked up inside a dungeon and levelled as you go."""

    name: DisplayText
    bonus: str
    increment: Numeric
    rarity: str
    description: DisplayText
    level_text: DisplayText
    base_value: Numeric
    max_level: Count
    #: The achievement whose completion unlocks the item (`UnlockinRNGitems`).
    #: `None` for an item no achievement unlocks: the table holds 0 there, and
    #: the game then says only "How TF should I know".
    unlock_achievement: DisplayText | None = None
    #: The world whose achievements hold :attr:`unlock_achievement`; `None` with it.
    unlock_world: str | None = None

    class Meta:
        match_on = "name"

    def render(self) -> str:
        return self.name

    def own_curve(self) -> LevelCurve | None:
        """``DungItems[6] + DungItems[2] × level`` (``DungeonCalc("BonusCalcs", 1)``)."""
        return LevelCurve.per_level(self.increment, self.base_value)

    def bonus_face(self, slot: int | None, text: str) -> BonusFace:
        """An RNG item shows a level one past its upgrades."""
        return BonusFace(name=str(self.name), text=text, curve=counted(self.bonus_curve, offset=-1))

    def term_keys(self) -> list[tuple[TermKey, int | None]]:
        """The key a stat formula's term finds the row by: its ``bonus``."""
        return [(str(self.bonus), None)]
