"""What a monster drops for the three Master Classes."""

from __future__ import annotations

import math

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Numeric


class TypeRange(Model):
    """From ``start`` coins the type is ``min(floor(coins / per) % modulo, most)``."""

    class Meta:
        whole = True

    start: Numeric
    per: Numeric
    modulo: int
    most: int


class TypeRule(Model):
    """The kind whose ``listed`` coin amounts hold the coins, else the first of
    ``ranges`` the coins reach, else ``otherwise``."""

    listed: dict[str, list[float]]
    ranges: list[TypeRange]
    otherwise: int

    def kind(self, coins: float) -> int:
        """The drop's number, by the monster's coins."""
        for kind, amounts in self.listed.items():
            if math.floor(coins) in amounts or coins in amounts:
                return int(kind)
        for one in self.ranges:
            if coins >= float(one.start):
                return int(min(math.floor(coins / float(one.per)) % one.modulo, one.most))
        return self.otherwise


class QuantityStep(Model):
    """For a type from ``type_from``: a ``listed`` amount for the coins, else
    ``max(least, (max(1, coins - after) / divide) ** power)``."""

    type_from: int
    least: Numeric
    after: Numeric
    divide: Numeric
    power: Numeric
    listed: dict[str, float]


class ClassRoll(Model):
    """One class's roll on a kill: at ``chance``, one to ``most`` of the item.

    Only a monster whose first drop is its coins, whose id holds none of
    ``excluded``, off map ``excluded_map``. ``types`` and ``quantities`` are
    empty where another fact holds them (the Wind Walker's dust is
    `tempest_drops`').
    """

    chance: Numeric
    most: int
    excluded: list[str]
    excluded_map: int | None = None
    item_prefix: str
    types: TypeRule | None = None
    quantities: list[QuantityStep] = []

    def gives(self, monster: str) -> bool:
        """Whether the roll can happen on this monster, by its id."""
        return not any(fragment in monster for fragment in self.excluded)

    def item(self, coins: float) -> str | None:
        """The item the roll drops, where this rule says which."""
        return f"{self.item_prefix}{self.types.kind(coins)}" if self.types is not None else None

    def quantity(self, coins: float) -> float | None:
        """How many of it one drop gives, before the player's bonuses."""
        if self.types is None:
            return None
        kind = self.types.kind(coins)
        for step in self.quantities:
            if kind >= step.type_from:
                listed = step.listed.get(str(float(coins)))
                if listed is not None:
                    return float(listed)
                raw = (max(1.0, coins - float(step.after)) / float(step.divide)) ** float(step.power)
                return float(max(float(step.least), raw))
        return None


class ClassDrops(Model):
    """The three classes' rolls, and the Wind Walker's Novadust and medallion.

    A medallion drops only from a monster ``RANDOlist[medallion_list]`` names.
    """

    bones: ClassRoll
    dust: ClassRoll
    tachyons: ClassRoll
    medallion_list: int
    medallion_item: str
    novadust_item: str
