"""An item that carries a description a player reads."""

from __future__ import annotations

from typing import Self

from idleonwikibot.models._core.definition import ItemDefinition
from idleonwikibot.models.item.specific.base_item import BaseItem


class DescItem(BaseItem):
    """An item with the game's eight description lines joined into one.

    Most kinds of item are exported as this: fish, bugs, critters, souls, quest
    items, currencies and the rest have a name, a price and something written on
    them, and nothing else worth modelling.

    Subclasses override :meth:`describe` where the raw lines are not the whole
    story -- an ore's text has placeholders in it, a carry bag has no text at all
    and its description is assembled from what the bag holds.
    """

    description: str

    @classmethod
    def from_definition(cls, definition: ItemDefinition) -> Self:
        item = BaseItem.from_definition(definition)
        return cls(
            **item.model_dump(),
            description=cls.describe(definition),
        )

    @classmethod
    def describe(cls, definition: ItemDefinition) -> str:
        """The item's description, as a player sees it.

        Raises:
            MissingBlock: If the item has no description lines at all.
        """
        return definition.require_described().description
