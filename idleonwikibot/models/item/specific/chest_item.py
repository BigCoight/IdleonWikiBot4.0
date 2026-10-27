"""Storage chest upgrades."""

from __future__ import annotations

from typing import Self

from idleonwikibot.models._core.definition import ItemDefinition
from idleonwikibot.models._core.types import Count
from idleonwikibot.models.item.specific.base_item import BaseItem
from idleonwikibot.models.item.specific.desc_item import DescItem

#: What a chest with no ordering entry carries: the chest is real and its slots
#: are real, only its place in the list is unknown.
NO_ORDER = -1


class ChestItem(DescItem):
    """A one-use item that permanently widens the storage chest."""

    #: Position in the storage list, from 1. `StorageOrderRepo` counts from 0.
    order: Count
    level: Count

    @classmethod
    def from_definition(
        cls, definition: ItemDefinition, order: int | None = None
    ) -> Self:
        equip = definition.require_equip()
        return cls(
            **BaseItem.from_definition(definition).model_dump(),
            description=cls.describe(definition),
            order=NO_ORDER if order is None else order + 1,
            level=equip.lv_req_to_equip,
        )

    @classmethod
    def describe(cls, definition: ItemDefinition) -> str:
        slots = definition.detail.level_req_to_craft
        if slots is None:
            # The column holds a category label on items that are not crafted.
            # Every bag and chest in 1.19 has a number; a label here would mean
            # the sentence has nothing to say, not that it grants no slots.
            raise ValueError(
                f"{definition.detail.internal_name!r} has a craft category "
                f"rather than a slot count"
            )
        return (
            f"Hold down to permanently add +{slots} Slots to your Storage "
            f"Chest. Can only be used once."
        )

    class Meta(BaseItem.Meta):
        hide = ("order",)
