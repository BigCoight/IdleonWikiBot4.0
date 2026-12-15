"""Each Tempest weapon and ring's stat ranges as a table row, from `TempestGearRepo`."""

from __future__ import annotations

from typing import Self

from idleonwikibot.core.wiki.drop_rolls import (
    SPAN,
    at_map,
    roll_words,
    span_at_map,
    stone_words,
)
from idleonwikibot.core.wiki.row import Shown
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.models._core.types import spaced
from idleonwikibot.models.enemies.tempest_gear import TempestGear, TempestMap


class TempestGearRow(Shown[TempestGear]):
    """A Tempest weapon or ring as the table draws it: its name and misc bonus (the game's words), the maps it drops on,
    each stat's least and most as it drops and with every slot filled, the stone, and each stat's
    formula in words, the weapon power on the map picked above the table, and the maps it drops on."""

    name: str
    misc: str
    span: str
    map_least: float
    map_most: float
    power_least: float
    power_most: float
    misc_least: float
    misc_most: float
    stone: str
    stoned_power_least: float
    stoned_power_most: float
    stoned_misc_least: float
    stoned_misc_most: float
    formulas: list[str]
    #: The weapon power on the map picked above the table: least and most, as it drops and with every
    #: slot filled; none where the map adds nothing.
    #: The range's text where the picked map changes the weapon power; none where it does not.
    at_span: str | None
    power_at_least: str | None
    power_at_most: str | None
    stoned_at_least: str | None
    stoned_at_most: str | None
    #: The maps it drops on, for the table's map picker.
    on_maps: list[TempestMap]

    @classmethod
    def of(cls, one: TempestGear, source: Source, **given: object) -> Self:
        power = at_map(one.base_power, one.power_roll)
        stoned = at_map(one.base_power, one.power_roll, one.slots * one.stone_power)
        return cls(
            name=spaced(one.name), misc=spaced(one.misc), span=SPAN,
            map_least=one.maps.least, map_most=one.maps.most,
            power_least=one.weapon_power.least, power_most=one.weapon_power.most,
            misc_least=one.misc_bonus.least, misc_most=one.misc_bonus.most,
            stone=spaced(one.stone_name),
            stoned_power_least=one.stoned_weapon_power.least, stoned_power_most=one.stoned_weapon_power.most,
            stoned_misc_least=one.stoned_misc_bonus.least, stoned_misc_most=one.stoned_misc_bonus.most,
            formulas=[roll_words("Weapon Power", one.base_power, one.power_roll),
                      roll_words("Misc", one.base_misc, one.misc_roll),
                      stone_words(one.slots, one.stone_power, one.stone_misc)],
            at_span=span_at_map(one.power_roll), power_at_least=power[0], power_at_most=power[1], stoned_at_least=stoned[0], stoned_at_most=stoned[1],
            on_maps=one.on_maps,
        )
