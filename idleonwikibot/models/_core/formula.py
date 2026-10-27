"""The game's bonus formulas.

Data sections do not store bonus *values*; they store a formula name and two
coefficients, and an effect string with ``{`` marking where the value goes::

    { "effect": "+{% Total Accuracy", "x1": 60, "x2": 100, "func": "decay" }

The game turns those into a number with ``_customBlock_ArbitraryCode5Inputs``, a
pure function of (formula, x1, x2, level) with thirteen named branches. It is small
and has been stable for years, so it is ported here rather than called through a
JavaScript engine.

**Three more names are here that it has no branch for.** `ButtonTasks` grows its
targets by ``exponent``, ``linear`` and ``step``, which the game computes
elsewhere and the developer's own notes write out as formulas. They count total
button clicks where the other thirteen count levels, and that is the only thing
the caller has to know: ``at(n)`` means *after n clicks* for those three.

The raw coefficients on their own leave the wiki rendering them as-is. This
module adds the two things a reader wants: the actual value at a level, and a
human-readable description of the curve.

**The curve itself is `models.common.scaling.Scaling`**, which holds the three
values and calls in here for both. A plain dataclass "attaching to any model
carrying func/x1/x2" is the tempting wrong answer: that is what `Scaling` is,
except that a `Model` can be a field, be diffed, be presented and be exported,
and a dataclass held by nothing can do none of those.
"""

from __future__ import annotations

import math
from collections.abc import Callable

from idleonwikibot.core.extract.errors import ExtractionError


class UnknownFormula(ExtractionError):
    """A formula name that ``ArbitraryCode5Inputs`` has no branch for.

    The game returns 0 for these. This raises instead: a silently exported zero
    bonus is a plausible-looking value in place of a real one.
    """

    def __init__(self, name: str) -> None:
        self.name = name
        super().__init__(
            f"Unknown bonus formula {name!r}. If the game added a branch to "
            f"_customBlock_ArbitraryCode5Inputs, add it to models/_core/formula.py."
        )


def _add(x1: float, x2: float, level: float) -> float:
    if x2 == 0:
        return x1 * level
    return ((x1 + x2) / x2 + 0.5 * (level - 1)) / (x1 / x2) * level * x1


#: ``addDECAY``'s knee: ``x1`` a level up to here, then slowing (the game's
#: ``_customBlock_ArbitraryCode5Inputs``).
DECAY_KNEE = 50_000
#: How slowly ``addDECAY`` grows past its knee: half the knee's rate at this many levels on.
DECAY_SPAN = 150_000


def _add_decay(x1: float, x2: float, level: float) -> float:
    """``x1`` a level to :data:`DECAY_KNEE`, then approaching ``x1 * knee`` more."""
    if level < DECAY_KNEE + 1:
        return x1 * level
    past = level - DECAY_KNEE
    return x1 * min(DECAY_KNEE, level) + past / (past + DECAY_SPAN) * x1 * DECAY_KNEE


def _decay(x1: float, x2: float, level: float) -> float:
    return (x1 * level) / (level + x2) if (level + x2) else 0.0


def _decay_lower(x1: float, x2: float, level: float) -> float:
    return (x1 * (level + 1)) / (level + 1 + x2) - (x1 * level) / (level + x2)


# name -> (value at level, description template)
_BRANCHES: dict[str, Callable[[float, float, float], float]] = {
    "add": _add,
    "addLower": lambda x1, x2, level: x1 + x2 * (level + 1),
    "addDECAY": _add_decay,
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
    # The three `ButtonTasks` writes, which are **not** branches of
    # `ArbitraryCode5Inputs`: the game grows a button task's target somewhere
    # else, and that table is the only one in the build naming them. The
    # developer's own notes write them out as `exponent = B * N^#` -- where `#`
    # is total button clicks -- `linear = B + N * #` and `step = B + floor(#/N)`.
    #
    # **Two of the three are curves above under another name.** `linear` is
    # arithmetically `bigBase` and `step` is `intervalAdd`; they are registered
    # separately because the table writes those words, and a lookup that
    # silently answered to a different one would hide a real difference the day
    # the game introduces one.
    "exponent": lambda x1, x2, level: x1 * pow(x2, level),
    "linear": lambda x1, x2, level: x1 + x2 * level,
    "step": lambda x1, x2, level: x1 + math.floor(level / x2) if x2 else x1,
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


def number(value: float) -> str:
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
    a, b = number(x1), number(x2)

    if func == "add":
        if x2 == 0:
            return f"{a} per level"
        # Expands to level*(x1+x2) + x2*level*(level-1)/2: the first level gives
        # x1+x2, and each further level gives x2 more than the one before.
        return f"{number(x1 + x2)} for the first level, then {b} more each level"
    if func == "addLower":
        return f"{a} plus {b} per level"
    if func == "addDECAY":
        return f"{a} per level to level {DECAY_KNEE:,}, then slowing"
    if func == "decay":
        return f"approaches {a}, half of it at level {b}"
    if func in {"decayLower", "decayMultiLower"}:
        return f"the per-level gain of a curve approaching {a}, half at level {b}"
    if func == "decayMulti":
        return f"multiplier approaching {number(1 + x1)}x, half of it at level {b}"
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
    # The three `ButtonTasks` writes count total button clicks rather than
    # levels, and say so: they are the only table in the build that uses these
    # names, so the wording is theirs rather than a compromise between two
    # subjects.
    if func == "exponent":
        return f"{a}, multiplied by {b} for every click"
    if func == "linear":
        return f"{a}, plus {b} per click"
    if func == "step":
        return f"{a}, plus 1 every {b} clicks"
    return f"{a} per level, less {b} per level spent"


# A small spread, dense at the bottom where most bonuses do their moving.
DEFAULT_SAMPLE_LEVELS = (1, 10, 25, 50, 100)
