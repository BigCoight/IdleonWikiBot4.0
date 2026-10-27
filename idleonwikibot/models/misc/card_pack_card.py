"""One card a card pack can give, with the odds of one pack giving it."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, Numeric


class CardPackCard(Model):
    """One card of one pack, for a new account.

    Read through `CardPackCardRepo` from the pack's roll outcomes.
    """

    #: The pack's item id (``CardPack3``).
    pack: str
    #: The card's item id.
    item: str
    #: How many cards one pack pulls.
    passes: Count
    #: The card's chance on each pass, in pass order.
    per_pass: list[Numeric]
    #: The chance that one pack gives at least one of the card.
    chance: Numeric
    #: The copies a pull gives, where every pull of the card states the same
    #: literal; None where any pull's amount is computed (a border's tier).
    quantity: Numeric | None = None

    def render(self) -> str:
        return f"{self.pack}: {self.item}"
