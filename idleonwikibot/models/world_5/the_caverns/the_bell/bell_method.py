"""One of the ways the Bell can be improved."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.cost import Cost
from idleonwikibot.models._core.term_row import KeyedByIndex, WordsInDescription
from idleonwikibot.models._core.types import Count, DisplayText, Numeric


class BellMethod(Model, WordsInDescription, KeyedByIndex):
    """A Bell improvement method: what it raises, and what it costs.

    Three `HolesInfo` entries by position: the text (`[60]`), the base cost
    (`[42]`) and a multiplier (`[61]`). ``BellCosts`` charges the base cost
    times ``1.25 ** level`` for method 0, ``1.5 ** level`` for method 2 and
    ``1.1 ** level`` for the rest; ``BellMethodsQTY`` gives
    ``2 * level * max(1, building_45 * multiplier)``, so the multiplier counts
    once the Hole's building 45 is built. What each method is paid in is chosen
    in code, not stored.
    """

    #: The position in `HolesInfo[60]`, from 0.
    index: Count
    description: DisplayText
    #: `HolesInfo[42]`. That list is longer than the methods; the rest is read
    #: by nothing.
    base_cost: Numeric
    #: `HolesInfo[61]`.
    building_multiplier: Numeric

    class Meta:
        match_on = "index"
        hide = ("index",)
        #: ``BellCosts``.
        costs = (
            Cost(formula="{base_cost} * pow(ifequal({index}, 0, 1.25, ifequal({index}, 2, 1.5, 1.1)), L)"),
        )

    def render(self) -> str:
        return str(self.description)
