"""A level past the Arcade Shop's gold balls, with the currency its price is paid in."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, Numeric


class ArcadeBeyondStep(Model):
    """One level every bonus reaches past its gold ball levels: its price, the currency the
    price is taken from (an item, or a name the game writes where no item holds it) and what the
    bonus is multiplied by there."""

    level: Count
    price: Numeric
    multiplier: Numeric
    #: The item the currency counter counts, where one does.
    item: str | None = None
    #: The currency's name where no item holds it.
    name: str | None = None

    class Meta:
        match_on = "level"

    def render(self) -> str:
        return f"{self.level}: {self.price:g} of {self.item or self.name}, x{self.multiplier:g}"
