"""An amount the game steps by a power of a uniform draw: ``base * ratio ** floor(scale * r ** power)``."""

from __future__ import annotations

import math

from idleonwikibot.models._core.base import Model


class SteppedDraw(Model):
    """``base*Math.pow(ratio,Math.floor(scale*Math.pow(c.randomFloat(),power)))`` for a uniform ``r`` in [0, 1):
    step ``n`` gives ``base * ratio ** n``, drawn while ``n <= scale * r ** power < n + 1``."""

    base: float
    ratio: float
    scale: float
    power: float

    def amounts(self) -> list[tuple[float, float]]:
        """Each amount it can give and the chance of its step, smallest first."""
        top = math.ceil(self.scale) - 1 if self.scale.is_integer() else math.floor(self.scale)
        out: list[tuple[float, float]] = []
        for step in range(top + 1):
            low = math.pow(step / self.scale, 1 / self.power)
            high = min(1.0, math.pow((step + 1) / self.scale, 1 / self.power))
            out.append((self.base * math.pow(self.ratio, step), high - low))
        return out
