"""MinigameShopRow and DartsPlay."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.rule_price import RulePrice
from idleonwikibot.models._core.types import Count, Numeric
from idleonwikibot.models.account.minigames.darts_streak import DartsStreak
from idleonwikibot.models.account.minigames.minigame_upgrade import MinigameUpgrade


class MinigameShopRow(MinigameUpgrade):
    """An upgrade with its price by level (``HoopsUpgCost`` or ``DartsUpgCost``)."""

    cost: RulePrice | None = None


class DartsPlay(Model):
    """How a game of Throwy Darts runs: the wind re-rolled after every ``every``-th scoring hit, new wind
    ``new_wind_chance`` of the time while one blows, and what bullseyes in a row pay (``streaks``)."""

    every: Count
    new_wind_chance: Numeric
    streaks: list[DartsStreak]

    def render(self) -> str:
        return f"wind every {self.every} hits, {len(self.streaks)} streak rewards"
