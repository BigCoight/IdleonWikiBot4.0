"""Cards."""

from __future__ import annotations

from typing import Self

from idleonwikibot.models._core.definition import ItemDefinition
from idleonwikibot.models._core.types import Numeric
from idleonwikibot.models.cards.card import Card
from idleonwikibot.models.item.specific.base_item import BaseItem


class CardItem(BaseItem):
    """A card, named after the thing it is a card of.

    A card item's own display name is a placeholder; what a player sees is the
    monster's or item's name with " Card" after it, which is why the name is
    supplied by the repository rather than read from the entry.

    ``dropChance`` is optional and means what it says. Publishing 1 -- a hundred
    per cent -- for the 51 cards no table gives a chance for reads as
    "guaranteed" rather than "nobody has established where this comes from".
    """

    card_data: Card | None = None
    drop_chance: Numeric | None = None
    #: Where the chance comes from, where it is not the card's own monster: the
    #: source's reference and kind (`CardDropChance.source`, `source_kind`).
    drop_source: str = ""
    drop_source_kind: str = ""

    class Meta(BaseItem.Meta):
        #: **A card is compared as a card.** `CardRepo` publishes all 273 of
        #: them -- monster, effect, category, order -- so carrying the same row
        #: inside the item reports one change twice, once under the card's own
        #: name and once under the item that is a card of it.
        hide = ("card_data", "drop_source", "drop_source_kind")

    @classmethod
    def from_definition(
        cls,
        definition: ItemDefinition,
        card: Card | None = None,
        drop_chance: float | None = None,
        drop_source: str = "",
        drop_source_kind: str = "",
    ) -> Self:
        # No `display_name` argument: a card's name is `DisplayNameRepo`'s
        # answer and is filled in as the row is recorded, like every other
        # item's. This took one because the item table calls all 278 cards
        # `DONTFILL` and the repository had to reach past it here.
        base = BaseItem.from_definition(definition)
        return cls(
            **base.model_dump(),
            card_data=card,
            drop_chance=drop_chance,
            drop_source=drop_source,
            drop_source_kind=drop_source_kind,
        )
