"""What the forge smelts and what it burns: ores and oil barrels, from their items."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import DisplayText, Numeric


class ForgeOre(Model):
    """An ore the forge smelts, by its item id.

    Its item's ``Amount`` is the ores one bar takes and its ``Cooldown`` the
    seconds a bar takes in the first slot; the bar is the item ``<ore id>Bar``,
    as the forge names it.
    """

    item: str
    bar: str
    #: The bar's own name, from its item: ``Ore1Bar`` is Sparkie Bar.
    bar_name: DisplayText
    ores_per_bar: Numeric
    seconds_per_bar: Numeric

    class Meta:
        match_on = "item"
        hide = ("bar",)

    def render(self) -> str:
        return f"{self.ores_per_bar:g} {self.item} -> {self.bar}"


class ForgeOil(Model):
    """An oil barrel a forge slot burns, by its item id.

    Its item's ``Effect`` is what it boosts (``SpeedForge``, ``DoubleBarsForge``),
    ``Amount`` by how many percent, and ``Cooldown`` the percent chance a bar
    forged uses it up.
    """

    item: str
    effect: str
    boost: Numeric
    consumed: Numeric

    class Meta:
        match_on = "item"

    def render(self) -> str:
        return f"{self.item} {self.effect} +{self.boost:g}%"
