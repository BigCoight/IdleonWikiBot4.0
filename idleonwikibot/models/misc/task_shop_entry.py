"""One line of a task shop."""

from __future__ import annotations

from idleonwikibot.models.base import Model
from idleonwikibot.models.base import column as at
from idleonwikibot.models.types import Count, DisplayText, Numeric


class TaskShopEntry(Model):
    """A purchasable task-shop bonus, described over two lines.

    Six of the twelve columns are unnamed, and 3.0 did not name them either: its
    model reads `number1, number2, number3, text1, text2, extraStr`, which is the
    fork saying it did not know. They keep neutral names and are asked about in
    `reports/questions-for-the-developer.md`, addressed as `TaskShopDesc` columns.

    Columns 7 and 8 are the constants `bonusGiven` and `BonusPerLv` on all 48
    rows, so they say nothing about the row and are not carried.
    """

    description_1: DisplayText = at(0)
    description_2: DisplayText = at(1)
    x1: Numeric = at(2)
    x2: Numeric = at(3)
    x3: Numeric = at(4)
    x4: Numeric = at(5)
    #: A string, deliberately: a number on all 43 finished rows and the literal
    #: word `cost` on the five the game has not filled in yet, whose other
    #: columns read `IDK_YET`, `Descline2` and `Blank`. Coercing `cost` to
    #: nothing would need it in `types.BLANK_WORDS`, which every model shares.
    x5: DisplayText = at(6)
    #: `B|C|E|F|H`-style letters on some rows and the game's `Blank420q` on
    #: others. 3.0 called it `extraStr`.
    x6: DisplayText = at(9)
    #: What the purchase gives -- an item name, `TalentBook1`, or `Blank`.
    reward: str = at(10)
    x7: Numeric = at(11)

    #: Which of the six shops the row sits in.
    shop: Count = 0

    class Meta:
        width = 12
        match_on = "description_1"

    def render(self) -> str:
        return f"{self.description_1} {self.description_2}".strip()
