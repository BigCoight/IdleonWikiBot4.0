"""The game's bonus formulas.

Data sections do not store bonus *values*; they store a formula name and two
coefficients, and an effect string with ``{`` marking where the value goes::

    { "effect": "+{% Total Accuracy", "x1": 60, "x2": 100, "func": "decay" }

The game turns those into a number with ``_customBlock_ArbitraryCode5Inputs``, a
pure function of (formula, x1, x2, level) with thirteen named branches. It is small
and has been stable for years, so it is ported here rather than called through a
JavaScript engine.

3.0 exported the raw coefficients and left the wiki to render them as-is. This
module adds the two things that were missing: the actual value at a level, and a
human-readable description of the curve.
"""

from __future__ import annotations

import math
from collections.abc import Callable, Sequence
from dataclasses import dataclass

from idleonwikibot.core.extract.errors import ExtractionError


class UnknownFormula(ExtractionError):
    """A formula name that ``ArbitraryCode5Inputs`` has no branch for.

    The game returns 0 for these. We raise instead, because silently exporting a
    zero bonus is exactly the kind of quiet wrongness 4.0 is meant to remove.
    """

    def __init__(self, name: str) -> None:
        self.name = name
        super().__init__(
            f"Unknown bonus formula {name!r}. If the game added a branch to "
            f"_customBlock_ArbitraryCode5Inputs, add it to models/formula.py."
        )


def _add(x1: float, x2: float, level: float) -> float:
    if x2 == 0:
        return x1 * level
    return ((x1 + x2) / x2 + 0.5 * (level - 1)) / (x1 / x2) * level * x1


def _decay(x1: float, x2: float, level: float) -> float:
    return (x1 * level) / (level + x2) if (level + x2) else 0.0


def _decay_lower(x1: float, x2: float, level: float) -> float:
    return (x1 * (level + 1)) / (level + 1 + x2) - (x1 * level) / (level + x2)


# name -> (value at level, description template)
_BRANCHES: dict[str, Callable[[float, float, float], float]] = {
    "add": _add,
    "addLower": lambda x1, x2, level: x1 + x2 * (level + 1),
    "decay": _decay,
    "decayLower": _decay_lower,
    "decayMulti": lambda x1, x2, level: 1 + _decay(x1, x2, level),
    "decayMultiLower": _decay_lower,
    "bigBase": lambda x1, x2, level: x1 + x2 * level,
    "bigBaseLower": lambda x1, x2, level: x2,
    "intervalAdd": lambda x1, x2, level: x1 + math.floor(level / x2) if x2 else x1,
    "intervalAddLower": lambda x1, x2, level: (
        max(math.floor((level + 1) / x2), 0) - max(math.floor(level / x2), 0)
        if x2
        else 0
    ),
    "reduce": lambda x1, x2, level: x1 - x2 * level,
    "reduceLower": lambda x1, x2, level: x1 - x2 * (level + 1),
    "PtsSpentOnGuildBonus": lambda x1, x2, level: _add(x1, x2, level) - x2 * level,
}


def evaluate(func: str, x1: float, x2: float, level: float) -> float:
    """Compute a bonus value.

    Args:
        func: The formula name, e.g. ``"decay"``.
        x1: First coefficient, usually the magnitude.
        x2: Second coefficient, usually the scaling or interval.
        level: The upgrade/talent level.

    Raises:
        UnknownFormula: If the name has no branch.
    """
    branch = _BRANCHES.get(func)
    if branch is None:
        raise UnknownFormula(func)
    return branch(x1, x2, level)


def is_known(func: str) -> bool:
    return func in _BRANCHES


def _number(value: float) -> str:
    """Format a coefficient the way the wiki would want to read it."""
    if value == int(value):
        return str(int(value))
    return f"{value:g}"


def describe(func: str, x1: float, x2: float) -> str:
    """Describe the shape of a bonus curve in words.

    Meant to be readable next to the effect text, e.g. for
    ``decay, x1=60, x2=100`` this returns
    ``"approaches 60, half of it at level 100"``.

    Raises:
        UnknownFormula: If the name has no branch.
    """
    if not is_known(func):
        raise UnknownFormula(func)
    a, b = _number(x1), _number(x2)

    if func == "add":
        if x2 == 0:
            return f"{a} per level"
        # Expands to level*(x1+x2) + x2*level*(level-1)/2: the first level gives
        # x1+x2, and each further level gives x2 more than the one before.
        return f"{_number(x1 + x2)} for the first level, then {b} more each level"
    if func == "addLower":
        return f"{a} plus {b} per level"
    if func == "decay":
        return f"approaches {a}, half of it at level {b}"
    if func in {"decayLower", "decayMultiLower"}:
        return f"the per-level gain of a curve approaching {a}, half at level {b}"
    if func == "decayMulti":
        return f"multiplier approaching {_number(1 + x1)}x, half of it at level {b}"
    if func == "bigBase":
        return f"{a} base, plus {b} per level"
    if func == "bigBaseLower":
        return f"{b} per level"
    if func == "intervalAdd":
        return f"{a}, plus 1 every {b} levels"
    if func == "intervalAddLower":
        return f"1 more every {b} levels"
    if func == "reduce":
        return f"{a}, reduced by {b} per level"
    if func == "reduceLower":
        return f"{a}, reduced by {b} per level beyond the first"
    return f"{a} per level, less {b} per level spent"


@dataclass(frozen=True)
class Bonus:
    """A bonus formula together with its coefficients.

    Attaches to any model carrying ``func``/``x1``/``x2``: arcade bonuses, bubbles,
    talents, and the upgrade trees.
    """

    func: str
    x1: float
    x2: float

    def at(self, level: float) -> float:
        return evaluate(self.func, self.x1, self.x2, level)

    @property
    def description(self) -> str:
        return describe(self.func, self.x1, self.x2)

    def sample(self, levels: Sequence[int]) -> dict[str, float]:
        """Values at a few levels, for export.

        Off by default: for talents this would multiply the JSON size, and nothing
        consumes it yet.
        """
        return {str(level): self.at(level) for level in levels}

    def render(self, effect: str, level: float) -> str:
        """Substitute the value into an effect string.

        The game marks the slot with ``{``, as in ``"+{% Total Accuracy"``.
        """
        value = self.at(level)
        text = _number(value) if value == int(value) else f"{value:.4g}"
        return effect.replace("{", text, 1)


# A small spread, dense at the bottom where most bonuses do their moving.
DEFAULT_SAMPLE_LEVELS = (1, 10, 25, 50, 100)
