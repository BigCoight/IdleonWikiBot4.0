"""Weapons."""

from __future__ import annotations

from typing import Self

from idleonwikibot.models._core.definition import ItemDefinition
from idleonwikibot.models._core.types import Count
from idleonwikibot.models.item.specific.stat_item import StatItem


class WeaponItem(StatItem):
    """A weapon, which is armour plus how fast and how far it swings.

    A weapon's power is always weapon power -- there is no skill weapon -- so
    unlike armour it needs no split.
    """

    speed: Count
    reach: Count

    @classmethod
    def from_definition(cls, definition: ItemDefinition) -> Self:
        equip = definition.require_equip()
        return cls(
            **cls.stats(definition),
            speed=equip.speed,
            reach=equip.reach,
        )
