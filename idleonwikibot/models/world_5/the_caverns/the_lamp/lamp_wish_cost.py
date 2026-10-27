"""What one of the Lamp's curved wishes costs."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, Numeric


class LampWishCost(Model):
    """A wish whose cost is ``floor(base + per * level + level ** power)``, ``level`` the times made.

    ``below`` is the level from which the wish is no longer offered (its cost
    jumps to 999999); None where the game sets no limit.
    """

    wish: Count
    base: Numeric
    per: Numeric
    power: Numeric
    below: Count | None = None

    class Meta:
        match_on = "wish"

    def render(self) -> str:
        return f"wish {self.wish}: {self.base} + {self.per} L + L^{self.power}"
