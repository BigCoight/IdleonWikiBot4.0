"""Upgrade stones."""

from __future__ import annotations

from typing import Self

from idleonwikibot.models._core.definition import ItemDefinition
from idleonwikibot.models._core.types import despace, spaced
from idleonwikibot.models.items.base_item import BaseItem
from idleonwikibot.models.items.desc_item import DescItem

#: An upgrade stone whose description's first sentence names this is for tools, where the game's
#: "Weapon Power" effect means the tool's skill power instead ("Drag onto any Tool to apply").
TOOL = "Tool"


class StoneItem(DescItem):
    """An upgrade stone, whose real effects are in a column of their own.

    The description says what the stone is for; the ``Effect`` column says what
    it actually does, as ``name,value`` pairs separated by full stops. They are
    spliced together so the published sentence states the bonuses rather than
    leaving them in a column nobody reads.
    """

    #: The stone's tier, taken out of its display name.
    tier: str
    #: What a success adds, by the stat's name in the item's map (``Weapon_Power``, ``UQ1val``).
    effects: dict[str, float] = {}
    #: The percent chance an application succeeds (the ``Amount`` column).
    success: float = 0
    #: The upgrade slots an application uses up, success or not (the ``Trigger`` column).
    slots_used: float = 0

    @classmethod
    def from_definition(cls, definition: ItemDefinition) -> Self:
        return cls(
            **BaseItem.from_definition(definition).model_dump(),
            description=cls.describe(definition),
            tier=cls.tier_of(definition),
            effects=cls.effect_values(definition),
            success=float(definition.require_consumable().amount),
            slots_used=float(definition.require_consumable().trigger),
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
            ValueError: If a pair is not ``name,value``, naming the stone.
                Unpacking blind raises on a third comma anyway and says
                nothing.
        """
        block = definition.require_consumable()
        is_tool = TOOL in spaced(block.description.partition(".")[0]).split()
        rendered = []
        for name, value in cls._pairs(definition):
            readable = despace(name)
            if readable == "Weapon Power" and is_tool:
                readable = "Tool Skill Power"
            rendered.append(f"+{value} {readable}")
        return ", ".join(rendered)

    @classmethod
    def effect_values(cls, definition: ItemDefinition) -> dict[str, float]:
        """The ``Effect`` column by stat: ``Weapon_Power,12.UQ1val,50`` is ``{"Weapon_Power": 12, "UQ1val": 50}``.

        Raises:
            ValueError: As :meth:`effects_of`.
        """
        return {name: float(value) for name, value in cls._pairs(definition)}

    @classmethod
    def _pairs(cls, definition: ItemDefinition) -> list[tuple[str, str]]:
        """The ``Effect`` column's ``name,value`` pairs.

        Raises:
            ValueError: If a pair is not ``name,value``, naming the stone.
                Unpacking blind raises on a third comma anyway and says
                nothing.
        """
        pairs: list[tuple[str, str]] = []
        for pair in definition.require_consumable().effect.split("."):
            name, separator, value = pair.partition(",")
            if not separator:
                raise ValueError(
                    f"{definition.detail.internal_name!r} has the effect "
                    f"{pair!r}, which is not a name and a value"
                )
            pairs.append((name, value))
        return pairs
