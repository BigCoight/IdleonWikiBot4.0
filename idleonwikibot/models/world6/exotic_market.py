"""One Exotic Market upgrade."""

from __future__ import annotations

from idleonwikibot.models.base import Model
from idleonwikibot.models.base import column as at
from idleonwikibot.models.types import Count, DisplayText, Numeric


class ExoticMarketUpgrade(Model):
    """An exotic seed upgrade.

    Six columns beside the Night Market's nine, so a model of its own rather
    than a widened `MarketInfo`. Four of the six have no name anybody has worked
    out; the two that do are the ones the game writes as text.
    """

    name: DisplayText = at(0)
    bonus: DisplayText = at(1)
    x1: Numeric = at(2)
    x2: Numeric = at(3)
    x3: Numeric = at(4)
    x4: Count = at(5)

    class Meta:
        width = 6
        match_on = "name"

    def render(self) -> str:
        return f"{self.name}: {self.bonus}"


class OrbletMarketUpgrade(Model):
    """One Orblet Market upgrade.

Seven columns, all of them named by the developer's own notes -- whose
    header for this table is **byte-identical to `ZenithMarket`'s**, and two of
    the five fit `ZenithMarket`'s data better than this one's. See the fields.
    """

    name: DisplayText = at(0)
    #: The developer's notes: `Base Cost`.
    base_cost: Numeric = at(1)
    #: The developer's notes: `cost scale 1.N^lv`. Nine of the ten rows are
    #: between 1.08 and 1.5 as that says; one is `50`.
    cost_scaling: Numeric = at(2)
    #: The developer's notes: `Max LV`.
    max_level: Numeric = at(3)
    #: The developer's notes: `Bonus per LV`.
    bonus_per_level: Numeric = at(4)
    #: The developer's notes: `filler`. `1` on nine rows and `4` on one.
    filler: Numeric = at(5)
    description: DisplayText = at(6)

    class Meta:
        width = 7
        match_on = "name"

    def render(self) -> str:
        return str(self.name)
