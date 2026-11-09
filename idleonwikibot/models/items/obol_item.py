"""Obols."""

from __future__ import annotations

from typing import Self

from pydantic import Field

from idleonwikibot.models._core.definition import NO_BONUS, ItemDefinition, bonus_words
from idleonwikibot.models._core.types import Count
from idleonwikibot.models.items.naming import trailing_word
from idleonwikibot.models.items.stat_item import StatItem, skill_split
from idleonwikibot.models.items.tables import obol_families, skill_names


class ObolItem(StatItem):
    """An obol, which is a stat roll with a family and a rarity.

    Neither is written down. The family is the internal name's last camel-case
    part -- ``ObolBronzeCons`` is a Construction obol -- translated through
    `overrides/tables/item_tables.toml`; the rarity is the first word of the display
    name, ``Bronze Obol of the Beginner``.

    **The craft level, equip level and upgrade slots are the game's own values**
    -- 1, 1 and 0 for all 110 obols. Publishing all three as 0 invents two of
    them.
    """

    family: str
    rarity: str
    skill: str
    skill_power: Count
    #: The bonus slots the obol uses, by the words after their value (``% Drop Rate``,
    #: ``Base Damage``); kept for the pages that name them, never published with the obol.
    bonus_names: tuple[str, ...] = Field((), exclude=True)

    @classmethod
    def from_definition(cls, definition: ItemDefinition) -> Self:
        stats = cls.stats(definition)
        skill = cls.skill_of(definition)
        weapon_power, skill_power = skill_split(stats["weapon_power"], skill)
        equip = definition.require_equip()
        slots = (equip.uq1_text, equip.uq2_text)
        return cls(
            **{**stats, "weapon_power": weapon_power},
            family=cls.family_of(definition),
            rarity=definition.detail.display_name.split(" ")[0],
            skill=skill,
            skill_power=skill_power,
            bonus_names=tuple(bonus_words(text).strip() for text in slots if text != NO_BONUS),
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
