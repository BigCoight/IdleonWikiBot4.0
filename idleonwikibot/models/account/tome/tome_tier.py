"""A Tome tier: the number the Tome screen keeps for a player's standing, and its name."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model


class TomeTier(Model):
    """A tier by the Tome screen's number; below 0 is an account in no tier, which has no name."""

    tier: int
    name: str | None = None

    def render(self) -> str:
        return f"tier {self.tier}: Top {self.name}" if self.name else f"tier {self.tier}"


class TomeTierWish(TomeTier):
    """A tier with the Glimmerwick Candle's chance to come true there."""

    chance: float | None = None
