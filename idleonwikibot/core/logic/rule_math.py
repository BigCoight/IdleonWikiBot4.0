"""The ``Math`` functions and the engine's conversions a rule may call, over evaluated values: each takes
its arguments as JavaScript does, so ``Math.round("46")`` is 46, and refuses what Python refuses."""

from __future__ import annotations

import math
from collections.abc import Callable
from typing import Protocol

from idleonwikibot.core.extract.arithmetic import compare, measured, real
from idleonwikibot.core.extract.evaluate_values import js_round
from idleonwikibot.core.extract.evaluated import Evaluated


def number_text(value: Evaluated) -> str:
    if isinstance(value, float) and value.is_integer():
        return str(int(value))
    return str(value)


class MathFunction(Protocol):
    """A ``Math`` function: its arguments as the rule passes them, a number back."""

    def __call__(self, *values: Evaluated) -> float: ...


def _taking(values: tuple[Evaluated, ...], count: int) -> tuple[Evaluated, ...]:
    """``values`` where there are ``count`` of them.

    Raises:
        TypeError: As Python words it, for another count.
    """
    if len(values) != count:
        raise TypeError(f"takes {count} positional argument{'s' if count > 1 else ''} but {len(values)} were given")
    return values


def _pow(*values: Evaluated) -> float:
    """``Math.pow``: an overflow is infinity, as JavaScript gives, not an error."""
    first, second = (real(one) for one in _taking(values, 2))
    if first < 0 and not second.is_integer():
        # Python's power gives a complex number here, which no rule's number is.
        raise TypeError("float() argument must be a string or a real number, not 'complex'")
    if first == 0 and second < 0:
        raise ZeroDivisionError("0.0 cannot be raised to a negative power")
    try:
        return math.pow(first, second)
    except OverflowError:
        return math.inf


def _log(*values: Evaluated) -> float:
    (value,) = _taking(values, 1)
    return math.log(measured(value)) if compare(value, 0, ">") else float("-inf")


def _floor(*values: Evaluated) -> float:
    return float(math.floor(real(*_taking(values, 1))))


def _ceil(*values: Evaluated) -> float:
    return float(math.ceil(real(*_taking(values, 1))))


def _round(*values: Evaluated) -> float:
    return js_round(real(*_taking(values, 1)))


def _max(*values: Evaluated) -> float:
    return max(real(one) for one in values)


def _min(*values: Evaluated) -> float:
    return min(real(one) for one in values)


def _sqrt(*values: Evaluated) -> float:
    return math.sqrt(measured(*_taking(values, 1)))


def _abs(*values: Evaluated) -> float:
    return abs(measured(*_taking(values, 1)))


def _cos(*values: Evaluated) -> float:
    return math.cos(measured(*_taking(values, 1)))


def _sin(*values: Evaluated) -> float:
    return math.sin(measured(*_taking(values, 1)))


#: The ``Math`` functions a rule may call, as JavaScript defines them: each takes
#: its arguments as numbers, so ``Math.round("46")`` is 46.
MATH: dict[str, MathFunction] = {
    "pow": _pow, "floor": _floor, "ceil": _ceil, "round": _round, "max": _max, "min": _min,
    "log": _log, "sqrt": _sqrt, "abs": _abs, "cos": _cos, "sin": _sin,
}


def _as_number(value: Evaluated) -> Evaluated:
    return real(value)


def _string(value: Evaluated) -> Evaluated:
    return value if isinstance(value, str) else number_text(value)


#: Engine calls that convert their one argument and are otherwise transparent.
CONVERSIONS: dict[str, Callable[[Evaluated], Evaluated]] = {"asNumber": _as_number, "string": _string}

