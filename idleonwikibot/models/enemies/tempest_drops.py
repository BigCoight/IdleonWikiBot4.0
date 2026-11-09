"""What a monster drops in Tempest Form."""

from __future__ import annotations

import math

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Numeric


class DustRange(Model):
    """From ``start`` coins the dust type is ``floor(coins / per) % modulo``, at most ``most``."""

    class Meta:
        whole = True

    start: float
    per: float
    modulo: int
    most: int


class DustTypes(Model):
    """The dust type whose ``listed`` coin quantities hold a monster's coins, else
    the first of ``ranges`` its coins reach, else ``otherwise``."""

    listed: dict[str, list[float]]
    ranges: list[DustRange]
    otherwise: int


class GearRule(Model):
    """``floor(coins / per) % modulo`` below ``below``, else the kind whose ``listed``
    coin quantities hold the coins."""

    below: int
    per: int
    modulo: int
    listed: dict[str, list[float]]


class TempestDrops(Model):
    """The game's rules (``facts.enemies.tempest_drops``), each keyed by a
    monster's coins: the quantity of its first drop."""

    dust_types: DustTypes
    dust_quantities: list[dict[str, float]]
    weapons: GearRule
    rings: GearRule
    weakness_per: int
    weakness_modulo: int
    weapon_chance: Numeric
    ring_chance: Numeric
    stone_chance: Numeric
    novadust_chance: Numeric
    medallion_base: Numeric
    medallion_per: int
    medallion_power: Numeric
    accuracy_low_divide: Numeric
    accuracy_high_times: Numeric

    def dust_type(self, coins: float) -> int:
        """The dust the monster drops, by the game's number (item ``Dust<n>``)."""
        for kind, listed in self.dust_types.listed.items():
            if math.floor(coins) in listed:
                return int(kind)
        for one in self.dust_types.ranges:
            if coins >= one.start:
                return int(min(math.floor(coins / one.per) % one.modulo, one.most))
        return self.dust_types.otherwise

    def dust_quantity(self, coins: float) -> float:
        """How much dust a kill gives before the player's own bonuses."""
        kind = self.dust_type(coins)
        for step in self.dust_quantities:
            if kind >= step["type_from"]:
                return float((max(1.0, coins - step["after"]) / step["divide"]) ** step["power"])
        return 0.0

    def _gear(self, rule: GearRule, coins: float) -> int | None:
        drawn = math.floor(coins / rule.per) % rule.modulo
        if drawn < rule.below:
            return int(drawn)
        for kind, listed in rule.listed.items():
            if coins in listed:
                return int(kind)
        return None

    def weapon(self, coins: float) -> int | None:
        """The Tempest weapon the monster drops (``EquipmentBowsTempest<n>``), once the Compass allows it."""
        return self._gear(self.weapons, coins)

    def ring(self, coins: float) -> int | None:
        """The Tempest ring the monster drops (``EquipmentRingsTempest<n>``), once the Compass allows it."""
        return self._gear(self.rings, coins)

    def weakness(self, coins: float) -> int:
        """The element the monster is weak to, by the game's number."""
        return int(math.floor(coins / self.weakness_per + 0.5)) % self.weakness_modulo

    def medallion(self, map_id: int) -> float:
        """A medallion's chance on the map, before the player's own bonuses."""
        return float(1 / (self.medallion_base * (1 + math.floor(map_id / self.medallion_per)) ** self.medallion_power))

    def render(self) -> str:
        return f"weapon 1 in {1 / self.weapon_chance:g}, ring 1 in {1 / self.ring_chance:g}"
