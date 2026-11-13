"""Each Tempest weapon and ring's stat ranges as a table row, from `TempestGearRepo`."""

from __future__ import annotations

from typing import Self

from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.wiki.drop_rolls import map_box, roll_words, stone_words
from idleonwikibot.core.wiki.row import Shown
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.models._core.types import spaced
from idleonwikibot.models.enemies.tempest_gear import TempestGear

#: A range's text: its least at ``#``, its most at ``$``.
SPAN = "# – $"


class TempestGearRow(Shown[TempestGear]):
    """A Tempest weapon or ring as the table draws it: its name and misc bonus (the game's words), the maps it drops on,
    each stat's least and most as it drops and with every slot filled, the stone, and each stat's
    formula in words, and a box working out the weapon power on a typed map."""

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
    #: The weapon power at a typed map number: least and most, as it drops and with every slot filled.
    calculator: dict[str, Json] | None

    @classmethod
    def of(cls, one: TempestGear, source: Source) -> Self:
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
            calculator=map_box(one.item, one.base_power, one.power_roll, one.maps.least,
                               one.slots * one.stone_power),
        )
