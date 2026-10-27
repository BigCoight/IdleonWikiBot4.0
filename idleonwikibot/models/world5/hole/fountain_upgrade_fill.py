"""What the Fountain's upgrade screen fills an upgrade's ``$`` with."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.common.level_curve import LevelCurve
from idleonwikibot.models._core.types import Count


class FountainUpgradeFill(Model):
    """One Fountain upgrade's ``$``, by its water (0 Yellow, 1 Blue, 2 Green) and index.

    ``curve`` is the value as a curve of the upgrade's own level, with what
    other systems add held at none. None where the screen writes the
    fountain's running state (time to fill, chance of a royal stack) or the
    value lies on no curve the notation writes (a cap the game puts on it,
    ``min(16, 1 + bonus)``).
    """

    water: Count
    index: Count
    curve: LevelCurve | None = None
    #: What the screen shows at ``$`` where it reads the player's own state, as its repository declares it.
    shows: str | None = None

    def render(self) -> str:
        return f"fountain {self.water}:{self.index}: {self.curve.render() if self.curve else 'unread'}"

    class Meta:
        hide = ("index",)
