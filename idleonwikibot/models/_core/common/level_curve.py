"""What a number the game computes from one level is, as a curve: read by running it.

A screen fills a mark from an expression of the upgrade's level, often wrapped
in other blocks and in its own display rounding. Rather than restate the
expression, a repository runs the game's text at a few levels and this module
says which curve the values lie on: so much per level over a base, the
game's discount ``100 * (1 - 1 / (1 + per * level / 100))``, a step,
``per * ceil(level / every)``, a doubling, ``per * level * 2^floor(level /
every)``, a decay over a base, ``base + x1 * level / (x2 + level)``, or a
power, ``per^level``. A value that does not change with the level is a
constant.

**An upgrade with a most level is fitted over its own levels** (``most``): a
cap the game puts past the last level (``min(16, 1 + bonus)``) is then never
reached, and a value that jumps when the first level is bought (``1 +
min(4, 4 * bonus) + bonus / 100``) is fitted from level 1, its curve's base
the line's, which level 0 does not lie on.

**A fit is checked at every level it was run at, never assumed**: values that
lie on no curve here are refused, and the mark is then a number a page cannot
write. Coefficients are read at large levels (100 and up), so the screen's
rounding to a hundredth or a tenth moves one by less than a millionth; the
small levels (1 to 3) are where a step shows, and a line that fits the large
levels but not the small ones is not taken for one.
"""

from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from idleonwikibot.models._core.common.scaling import Scaling

import math
from collections.abc import Callable
from typing import Any, ClassVar

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.formula import evaluate

#: The levels a fill is run at. Level 0 gives the base; 1 to 3 show a step.
LEVELS = (0, 1, 2, 3, 100, 200, 700)

#: How far a run value may sit from its curve: the screen rounds to a tenth.
TOLERANCE = 0.051

#: The intervals a doubling is tried at: those the game's code doubles on.
DOUBLING_EVERY = (10, 20, 25, 50, 100)


class LevelCurve(Model):
    """A number the game computes from a level, as the curve it lies on.

    ``kind`` is ``constant`` (``base`` at every level), ``add`` (``base`` plus
    ``per`` a level; the game's ``reduce`` is ``add`` with a negative ``per``),
    ``cheaper`` (``100 * (1 - 1 / (1 + per * level / 100))``), ``ceil``
    (``per * ceil(level / every)``), ``double`` (``per * level * 2^floor(level
    / every)``), ``decay`` (``base + x1 * level / (x2 + level)``), ``power``
    (``per^level``), or one of the game's own scalings: ``decayMulti`` (``1 +
    x1 * level / (x2 + level)``), ``intervalAdd`` (``x1 + floor(level / x2)``),
    ``addDecay`` (``per`` a level, slowing past level 50,000), ``addRising``
    (the game's ``add`` with an ``x2``: ``x1 * level + x2 * level * (level + 1)
    / 2``) and ``charm`` (a Sneaking charm's ``ItemStat``: ``min(x1 + x2 *
    level / (50 + level), x2) + x2 * level / (900 + level)``).

    A repository holds a bonus's curve as one of these (``bonus_curve``), built
    from the game's formula columns, so every page reads the same curve.

    ``formula`` is a value no shape here draws (a square root, a capped power): its
    ``formula`` field holds it in the calculator's language, and the calculator works it.

    ``round`` is ``down`` where the game floors the value (a shrine's
    ``floor((level - 1) * increment + base)``).
    """

    class Meta:
        whole = True

    kind: str
    per: float = 0
    base: float = 0
    every: float = 0
    x1: float = 0
    x2: float = 0
    round: str = ""
    #: The value as a calculator formula over ``L`` and the page's fields, where it depends on more
    #: than the level (a blessing scaled by the character's efficiency); the other fields are its
    #: value with every field at its least. Empty on a curve of the level alone.
    formula: str = ""

    def at(self, level: float) -> float:
        """The curve's value at ``level``, floored where the game floors it."""
        value = self._unrounded(level)
        return float(math.floor(value)) if self.round == "down" else value

    def _unrounded(self, level: float) -> float:
        if self.kind == "formula":
            raise ValueError(f"a formula curve is worked by the calculator: {self.formula}")
        if self.kind == "intervalAdd":
            return evaluate("intervalAdd", self.x1, self.x2, level)
        if self.kind == "decayMulti":
            return evaluate("decayMulti", self.x1, self.x2, level)
        if self.kind == "addDecay":
            return evaluate("addDECAY", self.per, 0, level)
        if self.kind == "addRising":
            return evaluate("add", self.x1, self.x2, level)
        if self.kind == "charm":
            return min(self.x1 + self.x2 * level / (50 + level), self.x2) + self.x2 * level / (900 + level)
        if self.kind == "cheaper":
            return 100 * (1 - 1 / (1 + self.per * level / 100))
        if self.kind == "ceil":
            return self.per * math.ceil(level / self.every)
        if self.kind == "double":
            return self.per * level * math.pow(2, math.floor(level / self.every))
        if self.kind == "decay":
            return self.base + self.x1 * level / (self.x2 + level)
        if self.kind == "power":
            return math.pow(self.per, level)
        return self.base + self.per * level

    def render(self) -> str:
        return f"{self.kind}: base {self.base:g}, {self.per:g} per level"

    @classmethod
    def per_level(cls, per: float | None, base: float = 0) -> LevelCurve | None:
        """``base`` plus ``per`` a level; None where nothing is gained a level."""
        if per is None or float(per) == 0:
            return None
        return cls(kind="add", per=float(per), base=float(base))

    @classmethod
    def decayed(cls, x1: float | None, x2: float, base: float = 0) -> LevelCurve | None:
        """``base + x1 * level / (x2 + level)``; None where there is no ``x1``."""
        if x1 is None or float(x1) == 0:
            return None
        return cls(kind="decay", x1=float(x1), x2=float(x2), base=float(base))

    @classmethod
    def of(cls, scaling: Scaling | None) -> LevelCurve | None:
        """A :class:`~idleonwikibot.models._core.common.scaling.Scaling` as a curve, or None."""
        if scaling is None:
            return None
        return cls.of_scaling(str(scaling.func), scaling.x1, scaling.x2)

    @classmethod
    def of_scaling(cls, func: str, x1: float | None, x2: float | None) -> LevelCurve | None:
        """One of the game's scalings (``ArbitraryCode5Inputs``) as a curve, or
        None for a function that is not a curve of the level (``txt``, ``_``)."""
        if x1 is None:
            return None
        a, b = float(x1), float(x2 or 0)
        if func == "add":
            return cls(kind="addRising", x1=a, x2=b) if b else cls.per_level(a)
        if func == "addDECAY":
            return cls(kind="addDecay", per=a)
        if func == "decay":
            return cls.decayed(a, b)
        if func == "decayMulti":
            return cls(kind="decayMulti", x1=a, x2=b)
        if func == "bigBase":
            return cls(kind="add", base=a, per=b)
        if func == "intervalAdd" and b:
            return cls(kind="intervalAdd", x1=a, x2=b)
        if func == "reduce":
            return cls(kind="add", base=a, per=-b)
        return None


class BonusCurved(Model):
    """A row whose bonus grows with a level, and the curve it grows along.

    ``bonus_curve`` is built from the row's own columns once it is made
    (:meth:`own_curve`, which each model says), or set by the repository where
    the curve needs another table (a rule's constant, a fill repository). Every
    page that draws the bonus reads this one field.
    """

    #: What the bonus is at each level, as the game computes it; None where it
    #: does not grow with a level.
    bonus_curve: LevelCurve | None = None

    def model_post_init(self, context: Any, /) -> None:
        super().model_post_init(context)
        if self.bonus_curve is None:
            self.bonus_curve = self.own_curve()
        for key, made in self.other_curves().items():
            if getattr(self, key) is None:
                setattr(self, key, made)

    #: The field whose value times the level is the bonus, for a row whose own
    #: columns give that curve (:meth:`LevelCurve.per_level`).
    level_times: ClassVar[str] = ""
    #: The field holding the row's scaling, for a row whose own columns give it
    #: (:meth:`LevelCurve.of`).
    scaled_by: ClassVar[str] = ""

    def own_curve(self) -> LevelCurve | None:
        """The curve the row's own columns give: its scaling, or its value times the
        level, as the model declares; None where they give none."""
        if self.scaled_by:
            return LevelCurve.of(getattr(self, self.scaled_by))
        if self.level_times:
            return LevelCurve.per_level(getattr(self, self.level_times))
        return None

    def other_curves(self) -> dict[str, LevelCurve | None]:
        """The curves of the row's other marks (a talent's ``}``, a prayer's
        curse), by the field each is held in."""
        return {}


def _snap(value: float, figures: int = 10) -> float:
    """A coefficient cleared of the float noise a fit leaves (``0.09999999``)."""
    return float(f"{round(value, 9):.{figures}g}")


def levels_for(most: int | None) -> tuple[int, ...]:
    """The levels a fill is run at: :data:`LEVELS`, or an upgrade's own up to ``most``."""
    if most is None:
        return LEVELS
    return tuple(sorted({level for level in (0, 1, 2, 3, most // 3, 2 * most // 3, most) if level <= most}))


def _fits(curve: LevelCurve, values: dict[int, float]) -> bool:
    return all(abs(curve.at(level) - value) <= TOLERANCE for level, value in values.items())


def fit_level_curve(value_at: Callable[[int], float], most: int | None = None) -> LevelCurve | None:
    """The curve ``value_at`` lies on at :func:`levels_for`, or None if it lies on none.

    ``value_at`` runs the game's expression at a level; whatever it raises is
    the caller's to handle (a term the caller did not bind). ``most`` limits
    the run to an upgrade's own levels. A value that jumps when the first level
    is bought is fitted from level 1.
    """
    values = {level: float(value_at(level)) for level in levels_for(most)}
    found = _fit(values)
    if found is None and len(values) > 3:
        # A jump at the first level bought: the curve of the bought levels.
        found = _fit({level: value for level, value in values.items() if level > 0}, from_one=True)
    return found


def _fit(values: dict[int, float], from_one: bool = False) -> LevelCurve | None:
    """The first curve the values lie on, tried in order of simplicity."""
    levels = sorted(values)
    low, top = levels[0], levels[-1]
    first = 100 if 100 in values else levels[len(levels) // 2]
    if top == low:
        return None
    per = (values[top] - values[low]) / (top - low)
    base = values[low] - per * low
    if not from_one and 0 in values:
        base = values[0]
        per = (values[top] - base) / top
    linear = LevelCurve(kind="add", base=_snap(base), per=_snap(per))
    if linear.per == 0:
        linear = LevelCurve(kind="constant", base=linear.base)
    if _fits(linear, values):
        return linear
    if from_one:
        return None
    base = values[0]
    if base == 0 and 0 < values[first] < 100:
        per = _snap((100 / (100 - values[first]) - 1) * 100 / first, figures=4)
        cheaper = LevelCurve(kind="cheaper", per=per)
        if all(abs(cheaper.at(level) - value) <= TOLERANCE for level, value in values.items()):
            return cheaper
    decay = _decay(values)
    if decay is not None and _fits(decay, values):
        return decay
    if values[1] > 0 and top > 1 and base == 1:
        power = LevelCurve(kind="power", per=_snap(values[1], figures=6))
        if _fits(power, values):
            return power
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


def _decay(values: dict[int, float]) -> LevelCurve | None:
    """``base + x1 * level / (x2 + level)`` through level 0 and two others, or None."""
    levels = sorted(level for level in values if level > 0)
    if 0 not in values or len(levels) < 2:
        return None
    a, b = levels[len(levels) // 2], levels[-1]
    base = values[0]
    ya, yb = values[a] - base, values[b] - base
    denominator = ya / a - yb / b
    if ya <= 0 or yb <= ya or abs(denominator) < 1e-12:
        return None
    x2 = (yb - ya) / denominator
    if x2 <= 0:
        return None
    return LevelCurve(kind="decay", base=_snap(base), x1=_snap(ya * (x2 + a) / a, figures=6), x2=_snap(x2, figures=6))
