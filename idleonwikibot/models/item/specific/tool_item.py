"""Tools: hatchets, rods, nets, picks and DNA guns."""

from __future__ import annotations

from typing import Self

from idleonwikibot.models._core.definition import ItemDefinition
from idleonwikibot.models._core.types import Count
from idleonwikibot.models.item.specific.stat_item import StatItem
from idleonwikibot.models.item.specific.tables import tool_skills


class ToolItem(StatItem):
    """A tool, whose power is always skill power.

    Which skill comes from the item's ``typeGen`` rather than from its name, as
    armour's does: a pick is a mining tool whatever it is called. The mapping is
    in `overrides/tables/item_tables.toml` because the game never states it.
    """

    skill: str
    skill_power: Count
    speed: Count

    @classmethod
    def from_definition(cls, definition: ItemDefinition) -> Self:
        equip = definition.require_equip()
        stats = cls.stats(definition)
        return cls(
            **{**stats, "weapon_power": 0},
            skill=cls.skill_of(definition),
            skill_power=stats["weapon_power"],
            speed=equip.speed,
        )

    @classmethod
    def skill_of(cls, definition: ItemDefinition) -> str:
        return tool_skills().get(definition.detail.type_gen.value, "")
