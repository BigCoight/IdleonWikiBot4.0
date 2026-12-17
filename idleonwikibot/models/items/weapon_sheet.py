"""Where each weapon type and each attack animation sits on the weapon sheet."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count


class WeaponTypeFrame(Model):
    """``CustomMaps.NumberOfWeaponsMAP``: a weapon type's first frame on the weapon's one-frame
    animations, which a weapon's ``ID`` is added to."""

    #: The weapon ``Type`` as the game spells it (``SPEAR``).
    weapon_type: str
    offset: Count

    class Meta:
        match_on = "weapon_type"

    def render(self) -> str:
        return f"{self.weapon_type}: frame {self.offset} + ID"


class AttackFrames(Model):
    """``CustomMaps.TotalFramesPerSpriteForAnimationABC``: how many frames one weapon's block holds
    on an attack animation's weapon sheet."""

    animation: str
    frames: Count

    class Meta:
        match_on = "animation"

    def render(self) -> str:
        return f"{self.animation}: {self.frames} frames per weapon"
