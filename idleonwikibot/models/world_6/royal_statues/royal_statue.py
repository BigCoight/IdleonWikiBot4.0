"""A Royal Statue of the Armory: what it boosts and how its bonus grows."""

from __future__ import annotations

from idleonwikibot.models._core.common.level_curve import BonusCurved, LevelCurve
from idleonwikibot.models._core.term_row import KeyedByIndex, WordsInDescription
from idleonwikibot.models._core.types import Count, DisplayText, Numeric


class RoyalStatue(BonusCurved, WordsInDescription, KeyedByIndex):
    """A Royal Statue of the Armory: what it boosts, how its bonus grows, and what it takes.

    Read from entries 40, 41, 42 of the ragged ``Research`` list, in step, with
    the statue screen's rules (``RoyalG``): a statue is restored from nothing
    with its marble and enchanted a level higher with a parchment, each try
    spending :attr:`items_per_try` and succeeding at its chance.
    """

    #: The position within each entry, from 0.
    index: Count
    #: What the statue boosts; `{` and `}` are its bonus.
    description: DisplayText
    #: The bonus at level 1.
    base_bonus: Numeric
    #: What each level past the first adds.
    bonus_per_level: Numeric
    #: True where the game's text is a bare number: a statue the game holds a
    #: place for and has not written.
    placeholder: bool = False
    #: The name drawn on the statue screen, read off the picture the game draws
    #: it as; None where no picture is read.
    name: str | None = None
    #: The item a restore spends: the statue's marble.
    restore_item: str
    #: The chance one try restores the statue, from 0 to 1.
    restore_chance: Numeric
    #: The item an enchant spends.
    enchant_item: str
    #: The chance one try raises the statue from level 1 to 2, from 0 to 1.
    enchant_chance: Numeric
    #: The chance of one enchant at level ``L``, as the game writes it, with
    #: ``n`` the statue's :attr:`index`.
    enchant_rule: str
    #: How many of the item one try spends.
    items_per_try: Count

    class Meta:
        match_on = "index"
        hide = ("index",)

    def render(self) -> str:
        return self.name or str(self.description)

    def own_curve(self) -> LevelCurve | None:
        """``base + per × (level − 1)``; its ``}`` is one plus that over 100."""
        return LevelCurve.per_level(self.bonus_per_level, self.base_bonus - self.bonus_per_level)
