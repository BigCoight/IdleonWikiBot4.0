"""One sneaking floor."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, Numeric
from idleonwikibot.models.world_6.sneaking.sneaking_loot import SneakingLoot


class SneakingFloor(Model):
    """A sneaking floor, from the per-floor `NinjaInfo` entries by position.

    **These are the shipped values, before mastery.** Once an account has
    reached a mastery rank the game rescales the door, detection, coin and
    experience entries by that rank when it loads; a value here is what the
    list holds, not what a player at a mastery rank sees.
    """

    #: Position in the lists, from 0. The game's interface numbers floors from 1.
    floor: Count
    #: `NinjaInfo[3]`: the door's health.
    door_hp: Numeric
    #: `NinjaInfo[9]`: the constant *D* of the game's `DetectionDEC`,
    #: ``1 - 1.1 * S / (S + D)`` for stealth *S*; a stealth of ten times it
    #: reaches 0% detection.
    detection: Numeric
    #: `NinjaInfo[10]`: coin gain.
    coins: Numeric
    #: `NinjaInfo[11]`: experience gain.
    exp: Numeric
    #: `NinjaInfo[12 + floor]`, in the order the game lists them.
    loot: list[SneakingLoot] = []
    #: `NinjaInfo[1]`: added to the y position of the floor's `NinjaBoss`
    #: actor. `NinjaInfo[0]`, zero on every floor and read nowhere, is not
    #: modelled.
    boss_y_offset: Numeric
    #: `NinjaInfo[2]`: added to the x of the floor's door picture and bar on
    #: the sneaking screen.
    door_x_offset: Numeric

    class Meta:
        match_on = "floor"

    def render(self) -> str:
        return f"Floor {self.floor + 1}"
