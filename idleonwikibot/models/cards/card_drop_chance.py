"""How often a card drops."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Numeric, ShippedName


class CardDropChance(Model):
    """A card's drop chance: its own monster's, or the best other source's.

    **The card's own monster first.** A card is named for one monster
    (`Card.monster`), and that monster's drop list is the chance a player
    farming it gets. The same card is often in other tables too -- the dungeon
    version of the monster, a fishing pool, a boss's kill list -- and those
    disagree: Neyeptune drops its card 1 in 10,000 overworld and 1 in 100 in
    the Glacial Basement.

    **Only where the monster drops none, the highest other source**, which is
    then named by ``source`` (the drop's reference: a monster or table key, a
    fishing pool, or the dungeon monster) and ``source_kind`` (``Drop`` or
    ``Dungeon``). A source of 0 is no source. Card packs are not sources here.
    """

    drop_chance: Numeric

    #: The reference of the source the chance comes from, where it is not the
    #: card's own monster; empty where it is.
    source: str = ""

    #: ``Drop`` for a drop list or fishing pool, ``Dungeon`` for a dungeon's
    #: card chance; empty with ``source``.
    source_kind: str = ""

    #: The card item's shipped name -- `CardsA14` is `Nutto`.
    display_name: ShippedName = None

    def render(self) -> str:
        return f"{self.drop_chance:g}" + (f" ({self.source_kind} {self.source})" if self.source else "")

    class Meta:
        hide = ("source", "source_kind")
