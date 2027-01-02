"""A wish the Lamp grants."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.columns import column
from idleonwikibot.models._core.cost import Cost
from idleonwikibot.models._core.term_row import WordsInDesc
from idleonwikibot.models._core.types import Count, DisplayText, Numeric


class LampWish(Model, WordsInDesc):
    """One of ``LampWishes``: its name, price and speech. Its made count is ``Holes[21][index]``."""

    #: The wish's position in the Lamp's list, from 0.
    index: Count
    name: DisplayText = column(0)
    #: `LampWishCost = floor(wishes_taken * cost_increment + this)`, for every wish but
    #: the first and third.
    base_cost: Numeric = column(1)
    #: What each wish already taken adds to the cost.
    cost_increment: Numeric = column(2)
    #: Unread: nothing in the game reads column 3, which is `0` or `1`.
    unread_column_3: Numeric = column(3, asked=True)
    desc: DisplayText = column(4)

    class Meta:
        hide = ("index",)
        #: ``LampWishCost``, by the wishes already taken; the first and the third have a rule of their own.
        costs = (
            Cost(formula="ifequal({index}, 0, ifless(L, 11, floor(1 + (2 * L + pow(L, 2))), 999999), "
                         "ifequal({index}, 2, floor(1 + (2 * L + pow(L, 1.7))), floor(L * {cost_increment} + {base_cost})))"),
        )
        width = 5
        match_on = "name"

    def render(self) -> str:
        return str(self.name)


