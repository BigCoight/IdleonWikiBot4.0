"""Carry bags."""

from __future__ import annotations

from typing import Self

from idleonwikibot.models._core.definition import ItemDefinition
from idleonwikibot.models._core.types import Count
from idleonwikibot.models.item.specific.base_item import BaseItem
from idleonwikibot.models.item.specific.desc_item import DescItem
from idleonwikibot.models.item.specific.tables import pouches


class CarryBagItem(DescItem):
    """A material bag, whose description the game does not write down.

    The item's own description lines are empty. What a bag does is in two other
    columns -- its ``Class`` says which materials it covers, its equip level says
    the new capacity -- and the sentence a player reads is assembled from them.
    The material lists are in `overrides/tables/item_tables.toml`; the game only ever
    names the category.
    """

    #: Which bag in its series this is, from the item's own id.
    level: Count

    @classmethod
    def from_definition(cls, definition: ItemDefinition) -> Self:
        return cls(
            **BaseItem.from_definition(definition).model_dump(),
            description=cls.describe(definition),
            level=definition.detail.item_id,
        )

    @classmethod
    def describe(cls, definition: ItemDefinition) -> str:
        equip = definition.require_equip()
        category = str(equip.item_class)
        holds = pouches().get(category)
        if holds is None:
            raise ValueError(
                f"Carry bag {definition.detail.internal_name!r} is for "
                f"{category!r}, which overrides/tables/item_tables.toml does not list"
            )
        return (
            "Hold down on this bag to increase the Carry Capacity of the "
            f"following items to {equip.lv_req_to_equip}: {', '.join(holds)}"
        )
