"""A Worship enemy rank or size, and how it multiplies the enemy's health."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, Numeric


class WorshipEnemy(Model):
    """One rank (its skull) or one size, and its health multiplier.

    ``2inputs("WorshipMobHpMulti", size, rank)`` multiplies a totem's base
    health; it is a size's factor times a rank's, so each is published on its
    own: a size's at rank 0, a rank's as the rule's value over its value at
    rank 0.
    """

    #: ``rank`` or ``size``.
    kind: str
    #: The rank from 0, or the size from 1.
    number: Count
    #: A size's name; a rank has none in the game.
    name: str | None = None
    health: Numeric

    def render(self) -> str:
        return f"{self.kind} {self.number}: x{self.health:g}"


class WorshipScreen(Model):
    """What the tower-defence screen reads beside its tables.

    Size ``n`` is ``sizes[n - 1]``; an enemy wears skull ``min(rank,
    skull_cap)``; totem ``t`` drops ``soul_prefix + (soul_from + t)``; tower
    ``t`` is building ``tower_from + t``.
    """

    sizes: list[str]
    skull_cap: Count
    soul_prefix: str
    soul_from: Count
    tower_from: Count

    def render(self) -> str:
        return f"{len(self.sizes)} sizes, skulls to {self.skull_cap}"
