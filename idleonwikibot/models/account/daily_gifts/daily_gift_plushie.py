"""A Daily Gifts plushie: its set, and what each of its levels gives."""

from __future__ import annotations

from typing import Annotated

from pydantic import BeforeValidator

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.columns import column
from idleonwikibot.models._core.types import Count, DisplayText, Numeric

#: What the game's `GiveDailyPlushGains` looks for in a level's text: such a level adds its amount
#: to the set's bonus on every claimed day, rather than once while it is owned.
DAILY = "(Daily)"


class PlushieLevelBonus(Model):
    """A plushie level's bonus: its text, and the set bonus and amount where the cell names them.

    The cell is `text,bonus,amount` (`+{_$,0,200`: `{` is the amount, `$` the set bonus's stat);
    a cell with no comma is text alone (Moonmoon's last level).
    """

    text: DisplayText
    bonus: Count | None = None
    amount: Numeric | None = None

    @property
    def daily(self) -> bool:
        return DAILY in str(self.text)


def _level_cell(cell: object) -> object:
    if not isinstance(cell, str):
        return cell
    text, *named = cell.split(",")
    if not named:
        return {"text": text}
    bonus, amount = named
    return {"text": text, "bonus": bonus, "amount": amount}


LevelBonus = Annotated[PlushieLevelBonus, BeforeValidator(_level_cell)]


class DailyGiftPlushie(Model):
    """One row of `GiftsPlushies`. A set's `PlushieN` reward is the plushie at position N."""

    plushie: Count
    #: The set (`GiftsSets` row) whose bonuses the plushie raises: `BonusQtyBase` adds to set
    #: `GiftsPlushies[p][0]`.
    set: Count = column(0)
    name: DisplayText = column(1)
    #: Picks the plushie's frame and title glyphs on its screen.
    rarity: Count = column(2)
    #: Unread: nothing in the game reads column 3, which is `f` in every row.
    unread_column_3: DisplayText = column(3, asked=True)
    #: Unread: nothing in the game reads column 4, which is `f` in every row.
    unread_column_4: DisplayText = column(4, asked=True)
    #: Columns 5 + level: `BonusQtyBase` and `GiveDailyPlushGains` read levels 0 to `PlushieLvMax`.
    level_0: LevelBonus = column(5)
    level_1: LevelBonus = column(6)
    level_2: LevelBonus = column(7)
    #: Unread: levels past `PlushieLvMax`; columns 8 to 10 are `_` in every row.
    unread_level_3: DisplayText = column(8, asked=True)
    unread_level_4: DisplayText = column(9, asked=True)
    unread_level_5: DisplayText = column(10, asked=True)

    class Meta:
        match_on = "plushie"
        title = "name"

    def render(self) -> str:
        return str(self.name)
