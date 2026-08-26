"""Upgrade stones."""

from __future__ import annotations

from typing import Self

from idleonwikibot.models.item.definition import ItemDefinition
from idleonwikibot.models.item.specific.base_item import BaseItem
from idleonwikibot.models.item.specific.desc_item import DescItem
from idleonwikibot.models.types import despace

#: An upgrade stone whose internal name starts with this is for tools, where
#: the game's "Weapon Power" effect means the tool's skill power instead.
TOOL_STONE_PREFIX = "StoneT"


class StoneItem(DescItem):
    """An upgrade stone, whose real effects are in a column of their own.

    The description says what the stone is for; the ``Effect`` column says what
    it actually does, as ``name,value`` pairs separated by full stops. They are
    spliced together so the published sentence states the bonuses rather than
    leaving them in a column nobody reads.
    """

    #: The stone's tier, taken out of its display name.
    tier: str

    @classmethod
    def from_definition(cls, definition: ItemDefinition) -> Self:
        return cls(
            **BaseItem.from_definition(definition).model_dump(),
            description=cls.describe(definition),
            tier=cls.tier_of(definition),
        )

    @classmethod
    def tier_of(cls, definition: ItemDefinition) -> str:
        """The tier, which the game only ever puts in the display name.

        Two spellings exist -- "Upgrade Stone A" and "Armor Upgrade Stone" --
        so both are tried before giving up.
        """
        name = definition.detail.display_name
        _, marker, after = name.partition("Upgrade Stone ")
        if marker and after:
            return after
        return name.split(" Upgrade Stone")[0].split(" ")[0]

    @classmethod
    def describe(cls, definition: ItemDefinition) -> str:
        block = definition.require_consumable()
        before, _, after = block.description.partition(".")
        after = after.replace("*", f"{block.amount:g}").replace(
            "#", f"{block.trigger:g}"
        )
        return f"{before}. {cls.effects_of(definition)}.{after}"

    @classmethod
    def effects_of(cls, definition: ItemDefinition) -> str:
        """The ``Effect`` column, as readable text.

        Raises:
            ValueError: If a pair is not ``name,value``. 3.0 unpacked these
                blind, so a third comma would have raised anyway -- this says
                which stone.
        """
        block = definition.require_consumable()
        is_tool = definition.detail.internal_name.startswith(TOOL_STONE_PREFIX)
        rendered = []
        for pair in block.effect.split("."):
            name, separator, value = pair.partition(",")
            if not separator:
                raise ValueError(
                    f"{definition.detail.internal_name!r} has the effect "
                    f"{pair!r}, which is not a name and a value"
                )
            readable = despace(name)
            if readable == "Weapon Power" and is_tool:
                readable = "Tool Skill Power"
            rendered.append(f"+{value} {readable}")
        return ", ".join(rendered)
