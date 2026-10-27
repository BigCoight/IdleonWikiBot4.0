"""Armour, jewellery and cosmetics."""

from __future__ import annotations

from typing import Self

from idleonwikibot.models._core.definition import ItemDefinition
from idleonwikibot.models._core.types import Count
from idleonwikibot.models.item.specific.naming import trailing_word
from idleonwikibot.models.item.specific.stat_item import StatItem, skill_split
from idleonwikibot.models.item.specific.tables import skill_names


class ArmourItem(StatItem):
    """Anything worn: helmets, shirts, pants, shoes, capes, rings, trophies.

    A piece of armour sometimes boosts a skill instead of dealing damage, and
    the game does not say which -- both come out of the same ``Weapon_Power``
    column. The only evidence is the internal name, which ends in the skill:
    ``EquipmentHatsMining3``. Numbers are stripped first, because the trailing
    number is the piece's index within its kind and would otherwise be the last
    word.
    """

    #: The skill this piece boosts, or empty if it boosts none.
    skill: str
    skill_power: Count

    @classmethod
    def from_definition(cls, definition: ItemDefinition) -> Self:
        stats = cls.stats(definition)
        skill = cls.skill_of(definition)
        weapon_power, skill_power = skill_split(stats["weapon_power"], skill)
        return cls(
            **{**stats, "weapon_power": weapon_power},
            skill=skill,
            skill_power=skill_power,
        )

    @classmethod
    def skill_of(cls, definition: ItemDefinition) -> str:
        word = trailing_word(definition.detail.internal_name, keep_digits=False)
        return word if word in skill_names() else ""
