"""A Tempest weapon or ring: the range of each stat it drops with, and with its slots filled."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import DisplayText


class Roll(Model):
    """One stat a Tempest drop rolls: ``round(randomInt(low, high) * pow(randomFloatBetween(least, top),
    power) + times * floor(CurrentMap / per))``, by the stat's name in the drop's map; ``times`` 0 where
    the map adds nothing."""

    stat: str
    low: float
    high: float
    top: float
    power: float
    times: float = 0
    per: float = 1


class StatRange(Model):
    """A stat's least and most."""

    least: float
    most: float

    class Meta:
        whole = True


class TempestMap(Model):
    """A map a Tempest drop falls on: its number, the name a player sees and its world."""

    number: float
    name: DisplayText
    world: str


class TempestGear(Model):
    """One Tempest weapon or ring (`item`, `name`, `misc`, the game's words for its first misc bonus),
    the maps its monsters stand on (`maps`, least and most map number), each stat's range as it drops
    there (`weapon_power`, `misc_bonus`), and with every upgrade slot (`slots`) filled with `stone`, the
    stone that adds most (`stoned_weapon_power`, `stoned_misc_bonus`)."""

    item: str
    name: DisplayText
    kind: str
    misc: str
    maps: StatRange
    slots: int
    weapon_power: StatRange
    misc_bonus: StatRange
    stone: str
    stoned_weapon_power: StatRange
    stoned_misc_bonus: StatRange
    #: The rolls behind `weapon_power` and `misc_bonus`, where the drop rolls the stat.
    power_roll: Roll | None = None
    misc_roll: Roll | None = None
    #: The item's own weapon power and first misc value, which the rolls add to.
    base_power: float = 0
    base_misc: float = 0
    #: The stone's name.
    stone_name: DisplayText = ""
    #: What one `stone` adds to each.
    stone_power: float = 0
    stone_misc: float = 0
    #: Each map the item drops on, in map order.
    on_maps: list[TempestMap] = []
