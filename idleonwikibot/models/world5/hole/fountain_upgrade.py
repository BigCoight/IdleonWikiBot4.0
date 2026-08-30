"""One upgrade at the Fountain."""

from __future__ import annotations

from idleonwikibot.models.base import Model, column
from idleonwikibot.models.types import Count, DisplayText, Numeric

#: Column 1 holds this where an upgrade has nothing to unlock it.
NO_PREREQUISITE = -1


class FountainUpgrade(Model):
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

    name: DisplayText = column(0)

    #: The upgrade that unlocks this one, by its number in the same group;
    #: ``-1`` where nothing does.
    unlocked_by: Count = column(1)

    #: Two comma-separated numbers, unique to every row. Nothing in the bundle
    #: reads it, so it is carried under a neutral name rather than a guessed one.
    x1: str = column(2)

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

    def render(self) -> str:
        return f"{self.group}.{self.index} {self.name}"
