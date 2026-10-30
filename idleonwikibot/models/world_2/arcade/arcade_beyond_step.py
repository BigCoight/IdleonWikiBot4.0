"""A level every bonus reaches past its gold ball levels, with the currency its price is taken from."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.currency import Currency
from idleonwikibot.models._core.types import Amount, Count, Numeric


class ArcadeBeyondStep(Model):
    """One level every bonus reaches past its gold ball levels: its price, the currency the
    price is taken from, and what the bonus is multiplied by there."""

    level: Count
    price: Amount
    currency: Currency
    multiplier: Numeric

    class Meta:
        match_on = "level"

    def render(self) -> str:
        return f"{self.level}: {self.price:g} of {self.currency.item or self.currency.name}, x{self.multiplier:g}"
