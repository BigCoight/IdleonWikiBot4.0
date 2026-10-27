"""Statues."""

from __future__ import annotations

from typing import Self

from idleonwikibot.models._core.definition import ItemDefinition
from idleonwikibot.models.item.specific.base_item import BaseItem
from idleonwikibot.models.item.specific.bonus_item import BonusItem
from idleonwikibot.models.item.statue import StatueData


class StatueItem(BonusItem):
    """A statue, whose effect lives in `StatueRepo` rather than in the item.

    The two are joined by the item's own id, which is the statue's position in
    that table. The bonus text keeps a stray ``@`` in the game's data, which is
    a marker for the display code and is taken out here.
    """

    statue_data: StatueData

    @classmethod
    def from_definition(
        cls, definition: ItemDefinition, statue: StatueData | None = None
    ) -> Self:
        """Build a statue.

        Raises:
            ValueError: If no statue data was supplied. A statue with no effect
                is not a statue; publishing an empty one would say it does
                nothing.
        """
        if statue is None:
            raise ValueError(
                f"{definition.detail.internal_name!r} is a statue with no entry "
                f"at StatueInfo[{definition.detail.item_id}]"
            )
        return cls(
            **BaseItem.from_definition(definition).model_dump(),
            description=cls.describe(definition),
            bonus=statue.effect.replace("@", ""),
            statue_data=statue,
        )
