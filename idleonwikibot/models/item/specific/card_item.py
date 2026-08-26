"""Cards."""

from __future__ import annotations

from typing import Self

from idleonwikibot.models.card.card import Card
from idleonwikibot.models.item.definition import ItemDefinition
from idleonwikibot.models.item.specific.base_item import BaseItem
from idleonwikibot.models.types import Numeric


class CardItem(BaseItem):
    """A card, named after the thing it is a card of.

    A card item's own display name is a placeholder; what a player sees is the
    monster's or item's name with " Card" after it, which is why the name is
    supplied by the repository rather than read from the entry.

    ``dropChance`` is optional and means what it says. 3.0 published 1 -- a
    hundred per cent -- for the 51 cards no table gives a chance for, which
    reads as "guaranteed" rather than "nobody has established where this comes
    from" (decision 84).
    """

    card_data: Card | None = None
    drop_chance: Numeric | None = None

    @classmethod
    def from_definition(
        cls,
        definition: ItemDefinition,
        display_name: str = "",
        card: Card | None = None,
        drop_chance: float | None = None,
    ) -> Self:
        base = BaseItem.from_definition(definition)
        return cls(
            **{
                **base.model_dump(),
                "display_name": display_name or base.display_name,
            },
            card_data=card,
            drop_chance=drop_chance,
        )
