"""How a new Tiny Cog's tier and kind are rolled."""

from __future__ import annotations

import math

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, Numeric
from idleonwikibot.models._core.units import Percent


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
    #: The Menagerie unlock that raises the tier cap by one (1.24 on).
    cap_unlock: Count | None = None

    @property
    def unlock(self) -> int | None:
        """The Menagerie unlock this build's roll reads, whichever it raises."""
        return self.climb_unlock if self.climb_unlock is not None else self.cap_unlock

    @property
    def unlock_raises(self) -> str | None:
        """What the unlock raises: the tier ``cap``, or the ``climbs`` the roll makes; none without one."""
        if self.cap_unlock is not None:
            return "cap"
        if self.climb_unlock is not None:
            return "climbs"
        return None

    def tier_chances(self, bonus: float = 0, unlocked: bool = False) -> list[float]:
        """The chance of each tier from 0 to the cap, with ``bonus`` percent added to the start's draw.

        ``unlocked`` is whether the Menagerie unlock is owned: one climb more, or a cap one tier higher.
        """
        lift = Percent.to_fraction(bonus)
        whole, part = math.floor(lift), lift - math.floor(lift)
        starts = {min(self.start_cap, whole): 1 - part}
        if part:
            starts[min(self.start_cap, whole + 1)] = starts.get(min(self.start_cap, whole + 1), 0) + part
        p = float(self.climb_chance)
        most = self.climbs + int(unlocked and self.climb_unlock is not None)
        climbs = [p**k * (1 - p) for k in range(most)] + [p**most]
        cap = self.tier_cap + int(unlocked and self.cap_unlock is not None)
        chances = [0.0] * (cap + 1)
        for start, start_chance in starts.items():
            for k, climb_chance in enumerate(climbs):
                chances[min(cap, start + k)] += start_chance * climb_chance
        return chances

    def unlock_changes(self, bonus: float = 0) -> bool:
        """Whether owning the Menagerie unlock changes any tier's chance at this start ``bonus``.

        A cap one tier higher changes nothing where no climb from the start reaches it.
        """
        if self.unlock is None:
            return False
        owned, without = self.tier_chances(bonus, unlocked=True), self.tier_chances(bonus)
        without += [0.0] * (len(owned) - len(without))
        return any(not math.isclose(a, b) for a, b in zip(owned, without, strict=True))

    def render(self) -> str:
        return ", ".join(f"T{tier + 1} {chance:.4g}" for tier, chance in enumerate(self.tier_chances()))
