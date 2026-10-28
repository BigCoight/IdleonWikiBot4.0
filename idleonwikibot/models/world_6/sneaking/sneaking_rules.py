"""How Sneaking's charms and gemstones grow, from the game's code."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Numeric


class SneakingRules(Model):
    """Constants of ``_customBlock_Ninja`` (``facts.world_6.sneaking.sneaking_charm_rule``).

    A charm at level ``LV`` gives ``min(base + growth * LV / (LV + first_half),
    growth) + min(growth * LV / (LV + second_half), growth)``: ``min(base,
    growth)`` at level 0, approaching twice its growth. A gemstone gives
    ``base + scale * n / (gem_half + n)`` for ``n`` collected.
    """

    first_half: Numeric
    second_half: Numeric
    gem_half: Numeric

    def render(self) -> str:
        return f"charms {self.first_half}/{self.second_half}, gems {self.gem_half}"
