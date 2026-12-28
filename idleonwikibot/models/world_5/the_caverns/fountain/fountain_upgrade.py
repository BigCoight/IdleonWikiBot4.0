"""One upgrade at the Fountain."""

from __future__ import annotations

from typing import ClassVar

from pydantic import Field

from idleonwikibot.models._core.columns import column
from idleonwikibot.models._core.common.level_curve import BonusCurved
from idleonwikibot.models._core.cost import Cost
from idleonwikibot.models._core.term_row import WordsInDescription
from idleonwikibot.models._core.types import Count, DisplayText, Numeric


class FountainUpgrade(BonusCurved, WordsInDescription):
    """A Fountain upgrade, its cost curve and what unlocks it.

    Every column but one is named by the game's own rules rather than inferred::

        Fountain_UpgUnlocked  HoleFountUPG[g][i][1] == -1
                              || Holes[31][g][ HoleFountUPG[g][i][1] ] >= 10
        Cost_FountainUPG      HoleFountUPG[g][i][4]
                              * pow(HoleFountUPG[g][i][5], Holes[31][g][i])
        CanWeAfford           Holes[9][30 + HoleFountUPG[g][i][3]] >= cost
        the bonus             Holes[31][g][i] * HoleFountUPG[g][i][6]

    -- so column 1 is another upgrade's number, column 3 picks the currency,
    columns 4 and 5 are the cost curve and column 6 is what one level gives.
    """

    #: Which of the section's three lists this came from. The game reads this
    #: upgrade's level from ``save.Holes[31][group]``.
    group: Count
    #: Position within the group, and the number every rule above indexes by.
    index: Count
    #: Whether the upgrade can be marbleized. ``CanWeBUY_Marbleize(g, i)`` is 0
    #: exactly where the not-marbleized list names it, as ``g_i``.
    can_marbleize: bool | None = True
    #: Where the Fountain's currencies start among the Hole's resources: given by the repository until a fact
    #: reads it, not a value of the upgrade's own.
    currencies_from: int = Field(default=0, exclude=True)

    name: DisplayText = column(0)

    #: The upgrade that unlocks this one, by its number in the same group;
    #: ``-1`` where nothing does.
    unlocked_by: Count = column(1)

    #: Where the upgrade's icon is drawn and clicked, as `x,y`.
    position: str = column(2)

    #: Which currency pays for it: the cost is taken from
    #: ``save.Holes[9][30 + this]``.
    currency: Count = column(3)

    #: Cost at level 0. The cost at level *n* is this times
    #: ``cost_multiplier ** n``.
    base_cost: Numeric = column(4)
    cost_multiplier: Numeric = column(5)

    #: What one level gives. The bonus is the level times this.
    bonus_per_level: Numeric = column(6)

    description: DisplayText = column(7)

    class Meta:
        width = 8
        match_on = "name"
        hide = ("index", "position")
        #: ``Cost_FountainUPG``: a first cost of 1 grows by the level too.
        costs = (
            Cost(formula="ifequal({base_cost}, 1, L + 1, {base_cost}) * pow({cost_multiplier}, L)"),
        )

    def render(self) -> str:
        return f"{self.group}.{self.index} {self.name}"

    #: The bonus is the level times this.
    level_times: ClassVar[str] = "bonus_per_level"

    @property
    def resource(self) -> int:
        """The Hole resource the upgrade is paid in: its currency past the resources before the Fountain's."""
        return self.currencies_from + self.currency

    def derived(self) -> dict[str, object]:
        """The resource the upgrade is paid in, worked out from its currency."""
        return {"resource": self.resource}


