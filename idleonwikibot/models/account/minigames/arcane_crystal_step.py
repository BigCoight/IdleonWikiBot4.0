"""One step of the Arcane Cultist crystal's bonus."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, Numeric


class ArcaneCrystalStep(Model):
    """The kills on a map that raise its Arcane crystal bonus to ``multiplier``."""

    #: The bonus as a multiplier, ``1 + percent / 100``.
    multiplier: Numeric
    #: The least kills on the map whose ``ArcaneType("ArcaneMapMulti")`` reaches it.
    kills_required: Count

    class Meta:
        match_on = "multiplier"

    def render(self) -> str:
        return f"{self.multiplier:g}x: {self.kills_required}"
