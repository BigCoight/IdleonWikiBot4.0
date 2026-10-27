"""Legacy's pull odds, which are weights and multipliers rather than thresholds."""

from __future__ import annotations

from collections.abc import Sequence

from idleonwikibot.models._core.base import Model

#: What the game's screen divides a weight by to get a percentage. The weight
#: is a reciprocal -- ``350`` is "one in 350" -- which is why the percentages
#: themselves are in no file.
WHOLE = 100.0


class CompanionLegacyOdds(Model):
    """One banner priced by weight, over five food tiers.

    The other banners walk cumulative thresholds and give every companion in a
    band the same share of it. This one gives **each companion its own weight**
    and scales the lot by the tier's multiplier.

    **A band is clipped, never scaled past the end.** Each band's scaled share
    is taken in order out of what is left, so the last band -- the commons --
    holds the remainder and reaches nought once the earlier bands fill the
    pool. That is the whole of "Tier 5 removes Legacy Common Companions": no
    rule says it, the arithmetic does.

    **One value in fifty-five is a hundredth out and it is not settled.** The
    commons read 15.09 here and 15.10 on the wiki, at the first food tier only;
    every other tier of theirs agrees to the digit. Taking the commons as the
    remainder gives 15.0952, and their own weight taken directly -- ``100 /
    6.62`` -- gives 15.1057, which is what the wiki shows. The two readings
    part company nowhere else, because from the second tier on the remainder is
    the smaller of them. It is left as the remainder: that is the reading the
    other four tiers vouch for, and a special case for one cell would be fitted
    to the disagreement rather than derived from anything.
    """

    #: One weight per companion, in the pool's own order. A reciprocal.
    weights: list[float] = []
    #: What each food tier multiplies a weight's share by, worst food first.
    multipliers: list[float] = []

    class Meta:
        match_on = "weights"

    def table(self, bands: Sequence[Sequence[int]]) -> list[list[float]]:
        """Every companion's chance per food tier, as a percentage.

        Args:
            bands: The members of each rarity band, rarest first, as positions
                within this banner rather than rows of `CompanionDB`.

        Returns:
            One list per companion, one entry per tier. **Empty where the pool
            and the weights disagree on how many companions there are**, which
            is a build whose banner changed size rather than a pool to price
            with the wrong numbers.
        """
        held = sum(len(one) for one in bands)
        if not self.weights or not self.multipliers or held != len(self.weights):
            return []
        return [
            [tier[at] for tier in (self._tier(one, bands) for one in self.multipliers)]
            for at in range(len(self.weights))
        ]

    def _tier(self, multiplier: float, bands: Sequence[Sequence[int]]) -> list[float]:
        """One food tier's chances, band by band, clipped by what is left."""
        out = [0.0] * len(self.weights)
        used = 0.0
        for band in bands[:-1]:
            want = sum(WHOLE / self.weights[at] * multiplier for at in band)
            take = min(want, max(0.0, WHOLE - used))
            used += take
            for at in band:
                out[at] = take / len(band)
        last = bands[-1]
        for at in last:
            out[at] = max(0.0, WHOLE - used) / len(last)
        return out

    def render(self) -> str:
        return f"{len(self.weights)} companions over {len(self.multipliers)} tiers"
