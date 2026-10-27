"""Ores."""

from __future__ import annotations

from idleonwikibot.models._core.definition import ItemDefinition
from idleonwikibot.models.item.specific.desc_item import DescItem


class OreItem(DescItem):
    """An ore, whose description has two blanks the game fills in at runtime.

    ``[`` is how many ores go into a bar and ``]`` how long that takes. The
    numbers are in the item's own effect columns, so the sentence can be
    finished here rather than published with the placeholders still in it --
    which is what `DescItem` would do.
    """

    @classmethod
    def describe(cls, definition: ItemDefinition) -> str:
        block = definition.require_consumable()
        return (
            block.description.replace("[", f"{block.amount:g}")
            .replace("]", f"{block.cooldown:g} Seconds")
        )
