"""Obols."""

from __future__ import annotations

from typing import Self

from idleonwikibot.models.item.definition import ItemDefinition
from idleonwikibot.models.item.specific.naming import trailing_word
from idleonwikibot.models.item.specific.stat_item import StatItem, skill_split
from idleonwikibot.models.item.specific.tables import obol_families, skill_names
from idleonwikibot.models.types import Count


class ObolItem(StatItem):
    """An obol, which is a stat roll with a family and a rarity.

    Neither is written down. The family is the internal name's last camel-case
    part -- ``ObolBronzeCons`` is a Construction obol -- translated through
    `overrides/item_tables.toml`; the rarity is the first word of the display
    name, ``Bronze Obol of the Beginner``.

    3.0 also published every obol's craft level, equip level and upgrade slots
    as 0. The game's own values are 1, 1 and 0 for all 110 of them, so two of
    those three were invented; what the data says is published instead.
    """

    family: str
    rarity: str
    skill: str
    skill_power: Count

    @classmethod
    def from_definition(cls, definition: ItemDefinition) -> Self:
        stats = cls.stats(definition)
        skill = cls.skill_of(definition)
        weapon_power, skill_power = skill_split(stats["weapon_power"], skill)
        return cls(
            **{**stats, "weapon_power": weapon_power},
            family=cls.family_of(definition),
            rarity=definition.detail.display_name.split(" ")[0],
            skill=skill,
            skill_power=skill_power,
        )

    @classmethod
    def skill_of(cls, definition: ItemDefinition) -> str:
        # Digits are kept, unlike armour: an obol's trailing digit is its
        # family, so stripping numbers would make every numbered obol look like
        # its metal.
        word = trailing_word(definition.detail.internal_name)
        return word if word in skill_names() else ""

    @classmethod
    def family_of(cls, definition: ItemDefinition) -> str:
        word = trailing_word(definition.detail.internal_name)
        suffix = word[-1] if word[-1:].isnumeric() else word
        return obol_families().get(suffix, suffix)
