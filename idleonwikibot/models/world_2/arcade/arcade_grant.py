"""What one Arcade reward hands out, from the code that grants it."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, Numeric


class ArcadeGrantItem(Model):
    """One item a grant can hand out, and the draw that picks it."""

    #: The item's id.
    item: str
    #: How many one grant hands out.
    qty: Count
    #: Picked while the bucket's own draw is below this (shared-draw picks).
    below: Numeric | None = None
    #: Picked at this chance of what is left (fresh-draw picks).
    chance: Numeric | None = None


class ArcadeGrant(Model):
    """One reward id's grant: items, account slots, currencies, gems, money, a portal.

    **A reward with several items hands out one of them**, picked by a draw:
    see :meth:`shares`. The amount a bucket pays is `ArcadeReward`'s, by the
    same id.
    """

    #: ``a7``, as `ArcadeReward` writes it.
    id: str
    items: list[ArcadeGrantItem] = []
    #: The bucket draw's upper bound on this reward's branch, where it picks
    #: among several items by that draw.
    upper: Numeric | None = None
    #: `OptionsListAccount` slots the grant raises.
    slots: list[Count] = []
    #: `CurrenciesOwned` keys the grant raises (``ObolFragments``).
    currencies: list[str] = []
    gems: bool = False
    money: bool = False
    #: A picture the grant places on the board instead (``PachiDice``).
    placed: str | None = None
    #: The portal the grant opens (``d0``).
    portal: str | None = None

    class Meta:
        match_on = "id"
        hide = ("id",)

    def shares(self, chance: float) -> list[float]:
        """Each item's share of the reward, given the reward's chance (0 to 1).

        A shared draw's branch spans ``upper - chance`` to ``upper``; each item
        takes the draw up to its ``below``, the last the rest. A fresh draw
        takes each item's ``chance`` of what the ones before it left.
        """
        if len(self.items) <= 1:
            return [1.0] * len(self.items)
        if any(one.below is not None for one in self.items) and self.upper is not None and chance:
            low = float(self.upper) - chance
            edges = [low] + [float(one.below) for one in self.items[:-1] if one.below is not None] + [float(self.upper)]
            return [(edges[at + 1] - edges[at]) / chance for at in range(len(self.items))]
        left, found = 1.0, list[float]()
        for one in self.items[:-1]:
            taken = left * float(one.chance or 0)
            found.append(taken)
            left -= taken
        return [*found, left]

    def render(self) -> str:
        return f"{self.id}: {[one.item for one in self.items] or self.slots or self.currencies or self.portal or self.placed}"
