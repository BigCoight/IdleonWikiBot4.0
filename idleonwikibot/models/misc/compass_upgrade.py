"""One compass upgrade."""

from __future__ import annotations

from idleonwikibot.models.base import Model
from idleonwikibot.models.base import column as at
from idleonwikibot.models.types import Count, DisplayText, Numeric


class CompassUpgrade(Model):
    """An upgrade, and which of the compass's five groups it belongs to.

    ``group`` is not on the row. Five `RANDOlist` entries hold the indices of
    each group's upgrades, and each names itself by its contents --
    `Elemental_Vision`, `Tempest_Damage`, `Tempest_Defence`, `Jade_Coinage`,
    `Abomination_Slayer_I`. The five partition 165 of the 173 upgrades with no
    overlap; the other 8 belong to no group and say so.
    """

    name: DisplayText = at(0)
    base_cost: Numeric = at(1)
    cost_scaling: Numeric = at(2)
    #: Which dust the upgrade is bought with.
    dust_type: Count = at(3)
    max_level: Count = at(4)
    bonus_value: Numeric = at(5)
    x1: Numeric = at(6)
    x2: Numeric = at(7)
    x3: Numeric = at(8)
    x4: Numeric = at(9)
    x5: Numeric = at(10)
    description: DisplayText = at(11)

    #: The group's name, or empty for the 8 in none.
    group: str = ""

    class Meta:
        width = 12
        match_on = "name"

    def render(self) -> str:
        return str(self.name)
