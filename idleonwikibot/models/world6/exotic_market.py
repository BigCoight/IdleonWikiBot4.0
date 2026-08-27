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

    Seven columns, five of them unnamed. The name and the description are the
    two the game writes as text.
    """

    name: DisplayText = at(0)
    x1: Numeric = at(1)
    x2: Numeric = at(2)
    x3: Numeric = at(3)
    x4: Numeric = at(4)
    x5: Numeric = at(5)
    description: DisplayText = at(6)

    class Meta:
        width = 7
        match_on = "name"

    def render(self) -> str:
        return str(self.name)
