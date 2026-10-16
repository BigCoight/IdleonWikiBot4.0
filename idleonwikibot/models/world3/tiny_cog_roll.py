"""How a new Tiny Cog's tier and kind are rolled."""

from __future__ import annotations

import math

from idleonwikibot.models.base import Model
from idleonwikibot.models.types import Count, Numeric


class TinyCogRoll(Model):
    """``floor(min(start_cap, random + bonus / 100))``, then up to ``climbs`` steps of
    ``climb_chance`` each, stopping at the first miss; the tier is at most ``tier_cap``.

    Tiers count from 0 here; the game names them T1 and up. ``kinds`` letters
    are equally likely.
    """

    start_cap: Count
    #: The Research grid square and the Jelly Operation bonus that lift the start.
    grid_bonus: Count
    jelly_bonus: Count
    climbs: Count
    #: The Menagerie unlock that adds one more climb, and with it a tier.
    climb_unlock: Count | None = None
    climb_chance: Numeric
    kinds: Count
    tier_cap: Count

    def tier_chances(self, bonus: float = 0, unlocked: bool = False) -> list[float]:
        """The chance of each tier from 0 to the cap, with ``bonus`` percent added to the start's draw.

        ``unlocked`` is whether the Menagerie unlock that adds one climb is owned.
        """
        lift = bonus / 100
        whole, part = math.floor(lift), lift - math.floor(lift)
        starts = {min(self.start_cap, whole): 1 - part}
        if part:
            starts[min(self.start_cap, whole + 1)] = starts.get(min(self.start_cap, whole + 1), 0) + part
        p = float(self.climb_chance)
        most = self.climbs + int(unlocked and self.climb_unlock is not None)
        climbs = [p**k * (1 - p) for k in range(most)] + [p**most]
        chances = [0.0] * (self.tier_cap + 1)
        for start, start_chance in starts.items():
            for k, climb_chance in enumerate(climbs):
                chances[min(self.tier_cap, start + k)] += start_chance * climb_chance
        return chances

    def render(self) -> str:
        return ", ".join(f"T{tier + 1} {chance:.4g}" for tier, chance in enumerate(self.tier_chances()))
