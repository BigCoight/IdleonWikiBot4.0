"""Fishing tackle, as an item."""

from __future__ import annotations

from typing import Self

from idleonwikibot.models.item.definition import ItemDefinition
from idleonwikibot.models.item.fishing_toolkit import FishingToolkit
from idleonwikibot.models.item.specific.base_item import BaseItem
from idleonwikibot.models.item.specific.desc_item import DescItem


class FishingToolkitItem(DescItem):
    """A weight or a line, carrying the tackle it adds to the toolkit.

    The tackle is keyed by the item's own internal name -- ``Weight3`` is the
    item and the tackle both -- so unlike statues and traps there is no offset
    to get wrong.

    3.0 called this ``FishingTKItem``.
    """

    fishing_toolkit: FishingToolkit

    @classmethod
    def from_definition(
        cls, definition: ItemDefinition, toolkit: FishingToolkit | None = None
    ) -> Self:
        """Raises: ValueError: If no tackle was supplied."""
        if toolkit is None:
            raise ValueError(
                f"{definition.detail.internal_name!r} is fishing tackle with no "
                f"entry in FishToolkitInfo"
            )
        return cls(
            **BaseItem.from_definition(definition).model_dump(),
            description=cls.describe(definition),
            fishing_toolkit=toolkit,
        )
