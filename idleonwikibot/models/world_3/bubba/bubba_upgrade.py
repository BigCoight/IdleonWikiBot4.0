"""BubbaUpgrade."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.columns import column
from idleonwikibot.models._core.cost import Cost
from idleonwikibot.models._core.term_row import WordsInDescription
from idleonwikibot.models._core.types import Count, DisplayText, Numeric


class BubbaUpgrade(Model, WordsInDescription):
    """One row of the game's BubbaUpg data."""

    name: DisplayText = column(0)
    #: The cost formula's last factor: `(...) * this`.
    cost_multiplier: Numeric = column(1)
    cost_exponent: Numeric = column(2)
    bonus: Count = column(3)
    max_level: Count = column(4)
    #: Unread: nothing in the game reads column 5, which is `0` in all 28 rows.
    unread_column_5: Count = column(5, asked=True)
    #: Unread: nothing in the game reads column 6, which is `0` in all 28 rows.
    unread_column_6: Count = column(6, asked=True)
    description: DisplayText = column(7)
    #: Whether the screen shows this upgrade's `$` as a discount: its position
    #: is in `BubbaFills.discounts`, from the game's code. `None` on a build
    #: extracted before that code fact existed.
    discount: bool | None = None

    class Meta:
        width = 8
        match_on = "name"
        costs = (Cost(
            formula="(pow({place} + 1, 2) * L + pow(2.4 + {place} / 3.65, {place}) * pow({cost_exponent}, L)) * {cost_multiplier}",
            levels="max_level",
        ),)

    def render(self) -> str:
        return str(self.name)
