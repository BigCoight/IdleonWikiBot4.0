"""What a number the game computes from one level is, as a curve: read by running it.

A screen fills a mark from an expression of the upgrade's level, often wrapped
in other blocks and in its own display rounding. Rather than restate the
expression, a repository runs the game's text at a few levels and this module
says which curve the values lie on: so much per level over a base, the
game's discount ``100 * (1 - 1 / (1 + per * level / 100))``, a step,
``per * ceil(level / every)``, or a doubling, ``per * level * 2^floor(level /
every)``. A value that does not change with the level is a constant.

**A fit is checked at every level it was run at, never assumed**: values that
lie on no curve here are refused, and the mark is then a number a page cannot
write. Coefficients are read at large levels (100 and up), so the screen's
rounding to a hundredth or a tenth moves one by less than a millionth; the
small levels (1 to 3) are where a step shows, and a line that fits the large
levels but not the small ones is not taken for one.
"""

from __future__ import annotations

import math
from collections.abc import Callable

from idleonwikibot.models.base import Model

#: The levels a fill is run at. Level 0 gives the base; 1 to 3 show a step.
LEVELS = (0, 1, 2, 3, 100, 200, 700)

#: How far a run value may sit from its curve: the screen rounds to a tenth.
TOLERANCE = 0.051

#: The intervals a doubling is tried at: those the game's code doubles on.
DOUBLING_EVERY = (10, 20, 25, 50, 100)


class LevelCurve(Model):
    """A number the game computes from a level, as the curve it lies on.

    ``kind`` is ``constant`` (``base`` at every level), ``add`` (``base`` plus
    ``per`` a level), ``cheaper`` (``100 * (1 - 1 / (1 + per * level / 100))``)
    ``ceil`` (``per * ceil(level / every)``) or ``double``
    (``per * level * 2^floor(level / every)``).
    """

    kind: str
    per: float = 0
    base: float = 0
    every: float = 0

    def at(self, level: float) -> float:
        """The curve's value at ``level``."""
        if self.kind == "cheaper":
            return 100 * (1 - 1 / (1 + self.per * level / 100))
        if self.kind == "ceil":
            return self.per * math.ceil(level / self.every)
        if self.kind == "double":
            return self.per * level * math.pow(2, math.floor(level / self.every))
        return self.base + self.per * level

    def render(self) -> str:
        return f"{self.kind}: base {self.base:g}, {self.per:g} per level"


def _snap(value: float, figures: int = 10) -> float:
    """A coefficient cleared of the float noise a fit leaves (``0.09999999``)."""
    return float(f"{round(value, 9):.{figures}g}")


def fit_level_curve(value_at: Callable[[int], float]) -> LevelCurve | None:
    """The curve ``value_at`` lies on at :data:`LEVELS`, or None if it lies on none.

    ``value_at`` runs the game's expression at a level; whatever it raises is
    the caller's to handle (a term the caller did not bind).
    """
    values = {level: float(value_at(level)) for level in LEVELS}
    base, top, first = values[0], LEVELS[-1], 100
    linear = LevelCurve(kind="add", base=_snap(base), per=_snap((values[top] - base) / top))
    if linear.per == 0:
        linear = LevelCurve(kind="constant", base=linear.base)
    if all(abs(linear.at(level) - value) <= TOLERANCE for level, value in values.items()):
        return linear
    if base == 0 and 0 < values[first] < 100:
        per = _snap((100 / (100 - values[first]) - 1) * 100 / first, figures=4)
        cheaper = LevelCurve(kind="cheaper", per=per)
        if all(abs(cheaper.at(level) - value) <= TOLERANCE for level, value in values.items()):
            return cheaper
    if base == 0 and values[1] > 0 and values[top] > 0:
        per = _snap(values[1])
        step = LevelCurve(kind="ceil", per=per, every=_snap(top * per / values[top], figures=6))
        if all(abs(step.at(level) - value) <= TOLERANCE for level, value in values.items()):
            return step
        for every in DOUBLING_EVERY:
            doubling = LevelCurve(kind="double", per=per, every=every)
            if all(abs(doubling.at(level) - value) <= TOLERANCE for level, value in values.items()):
                return doubling
    return None
