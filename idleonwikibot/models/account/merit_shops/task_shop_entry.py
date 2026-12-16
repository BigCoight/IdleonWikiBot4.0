"""One line of a task shop."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.columns import column as at
from idleonwikibot.models._core.types import Count, DisplayText, Numeric, spaced


class TaskShopEntry(Model):
    """A purchasable task-shop bonus, described over two lines.

    The columns are named from the shop's own code: what it checks before a
    purchase, what it deducts, and what it writes into the two description
    lines.

    Columns 7 and 8 are the constants `bonusGiven` and `BonusPerLv` on all 48
    rows, so they say nothing about the row and are not carried.
    """

    description_1: DisplayText = at(0)
    description_2: DisplayText = at(1)
    #: `0` when the purchase has no task requirement; otherwise `required_task` must be
    #: completed `required_task_count` times.
    requires_task: Numeric = at(2)
    #: Which of the shop's world's tasks must be completed: the shop writes *Complete
    #: {that task}*.
    required_task: Numeric = at(3)
    #: Completions of `required_task` needed at level 0; each level bought adds one.
    required_task_count: Numeric = at(4)
    #: The purchase is offered while its level is below this.
    max_level: Numeric = at(5)
    #: Merits the purchase costs; the unfinished rows hold the word `cost` here.
    cost: DisplayText = at(6)
    #: `|`-separated words, one per level, written where the description has `}`.
    #: `Blank420q` is none.
    level_text: DisplayText = at(9)
    #: What the purchase gives -- an item name, `TalentBook1`, or `Blank`.
    reward: str = at(10)
    #: What each level adds: written where the description has `{`, times the level.
    bonus_per_level: Numeric = at(11)

    #: Which of the six shops the row sits in.
    shop: Count = 0
    #: The monsters the upgrade speeds the respawn of: each world's second
    #: merit scales their respawn time by its bonus (`RANDOlist[0]`, `[1]`,
    #: `[15]` for worlds 1 to 3). `None` for every other upgrade.
    monsters: list[str] | None = None
    #: The anvil recipe each purchase unlocks, in purchase order, as the item's
    #: internal name (``facts.account.merit_shops.merit_recipe_unlocks``). `None` for a row
    #: that unlocks none.
    recipes: list[str] | None = None

    class Meta:
        width = 12
        match_on = "description_1"

    def shown_text(self, second_line: bool) -> str:
        """The purchase's text as the shop writes it, edge spaces kept: the first line, then the second where
        ``second_line`` (the shop draws it only where the purchase needs no task)."""
        lines = [spaced(self.description_1), *([spaced(self.description_2)] if second_line else [])]
        return " ".join(part for part in lines if part)

    def render(self) -> str:
        return f"{self.description_1} {self.description_2}".strip()

    def term_text(self, slot: int | None) -> str:
        """The upgrade's words, which the game writes over two lines."""
        return " ".join(str(one) for one in (self.description_1, self.description_2) if one).strip()
