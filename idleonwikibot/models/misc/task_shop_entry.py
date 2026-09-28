"""One line of a task shop."""

from __future__ import annotations

from idleonwikibot.models.base import Model
from idleonwikibot.models.base import column as at
from idleonwikibot.models.types import Count, DisplayText, Numeric


class TaskShopEntry(Model):
    """A purchasable task-shop bonus, described over two lines.

    The columns are named by what the task shop does with them. It allows a
    purchase while the world's merits reach `cost` (column 6), the purchases so
    far are under `max_purchases` (column 5), and either `requires_task` is 0 or
    the task at `required_task` has reached tier `required_tier` plus the
    purchases so far (columns 2 to 4, drawn as "Complete <task> <tier>"). The
    bonus is `bonus_per_purchase` (column 11) times the purchases. The shop
    draws `description_2` only where `requires_task` is 0; a purchase needing a
    task shows "Complete <task> <tier>" on that line instead.

    Columns 7 and 8 are the constants `bonusGiven` and `BonusPerLv` on all 48
    rows, so they say nothing about the row and are not carried.
    """

    description_1: DisplayText = at(0)
    description_2: DisplayText = at(1)
    #: 0 where the purchase needs no task; otherwise it needs `required_task`.
    requires_task: Numeric = at(2)
    #: The task, by its position in the world's task list, a purchase needs.
    required_task: Numeric = at(3)
    #: The tier of `required_task` the first purchase needs; each purchase
    #: after it needs one more.
    required_tier: Numeric = at(4)
    #: How many times the purchase can be made.
    max_purchases: Numeric = at(5)
    #: A string, deliberately: a number on all 43 finished rows and the literal
    #: word `cost` on the five the game has not filled in yet, whose other
    #: columns read `IDK_YET`, `Descline2` and `Blank`. Coercing `cost` to
    #: nothing would need it in `types.BLANK_WORDS`, which every model shares.
    cost: DisplayText = at(6)
    #: The words the description's `}` takes, `|`-separated: the word at the
    #: number of purchases made so far (`Shoes|Pants|Torso|Helmet|SoldOut`).
    #: `Blank420q` where the description has no `}`.
    fill_words: DisplayText = at(9)
    #: What the purchase gives -- an item name, `TalentBook1`, or `Blank`.
    reward: str = at(10)
    #: The bonus each purchase adds: what the description's `{` stands for.
    bonus_per_purchase: Numeric = at(11)

    #: Which of the six shops the row sits in.
    shop: Count = 0

    class Meta:
        width = 12
        match_on = "description_1"

    def render(self) -> str:
        return f"{self.description_1} {self.description_2}".strip()
