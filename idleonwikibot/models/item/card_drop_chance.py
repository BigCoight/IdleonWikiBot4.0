"""How often a card drops."""

from __future__ import annotations

from idleonwikibot.models.base import Model
from idleonwikibot.models.types import Numeric, ShippedName


class CardDropChance(Model):
    """The best chance of a card dropping, across every source that lists it.

    A card is often in more than one table -- the overworld monster's drop list,
    the dungeon version of the same monster, a fishing pool -- and the tables do
    not agree: 38 cards in 1.19 carry two or more different chances. **Keeping
    whichever is read last** publishes 20 cards at 0, because the dungeon pass
    comes last and a dungeon entry of 0 sits beside a monster that drops the
    card normally.

    So this is the highest chance any source gives, which is both what a player
    wants to know and independent of the order the sections are read in.
    """

    drop_chance: Numeric

    #: The card item's shipped name -- `CardsA14` is `Nutto`.
    display_name: ShippedName = None

    class Meta:
        leaf = True

    def render(self) -> str:
        return f"{self.drop_chance:g}"
