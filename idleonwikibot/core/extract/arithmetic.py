"""The data subset's arithmetic and comparisons on evaluated values, as Python computes them: numbers with
numbers, text with text where Python allows it, and the same refusal Python gives for anything else."""

from __future__ import annotations

from idleonwikibot.core.extract.evaluated import Evaluated

#: A number as the evaluator holds one; a flag is one too, as Python counts it.
type Number = int | float


def _name(value: Evaluated) -> str:
    return type(value).__name__


def numbers(left: Evaluated, right: Evaluated, symbol: str) -> tuple[Number, Number]:
    """Both operands as numbers.

    Raises:
        TypeError: As Python words it, where either is not a number.
    """
    if isinstance(left, (int, float)) and isinstance(right, (int, float)):
        return left, right
    raise TypeError(f"unsupported operand type(s) for {symbol}: '{_name(left)}' and '{_name(right)}'")


def number(value: Evaluated, symbol: str) -> Number:
    """One operand as a number.

    Raises:
        TypeError: As Python words it, where it is not one.
    """
    if isinstance(value, (int, float)):
        return value
    raise TypeError(f"bad operand type for unary {symbol}: '{_name(value)}'")


def whole(value: Evaluated) -> int:
    """``int(value)`` for a number or its text.

    Raises:
        TypeError: As Python words it, for anything else.
        ValueError: For text that is not a whole number.
    """
    if isinstance(value, (int, float, str)):
        return int(value)
    raise TypeError(f"int() argument must be a string, a bytes-like object or a real number, not '{_name(value)}'")


def added(left: Evaluated, right: Evaluated) -> Evaluated:
    """``left + right`` for two numbers or two lists (text is joined before this)."""
    if isinstance(left, list) and isinstance(right, list):
        return left + right
    first, second = numbers(left, right, "+")
    return first + second


def _ordered[T: (str, float)](left: T, right: T, symbol: str) -> bool:
    if symbol == "<":
        return left < right
    if symbol == "<=":
        return left <= right
    if symbol == ">":
        return left > right
    return left >= right


def compare(left: Evaluated, right: Evaluated, symbol: str) -> bool:
    """``left <symbol> right`` (``<``, ``<=``, ``>``, ``>=``) for two numbers or two texts.

    Raises:
        TypeError: As Python words it, for any other pair.
    """
    if isinstance(left, str) and isinstance(right, str):
        return _ordered(left, right, symbol)
    if isinstance(left, (int, float)) and isinstance(right, (int, float)):
        return _ordered(left, right, symbol)
    raise TypeError(f"'{symbol}' not supported between instances of '{_name(left)}' and '{_name(right)}'")


def real(value: Evaluated) -> float:
    """``float(value)`` for a number or its text.

    Raises:
        TypeError: As Python words it, for anything else.
        ValueError: For text that is not a number.
    """
    if isinstance(value, (int, float, str)):
        return float(value)
    raise TypeError(f"float() argument must be a string or a real number, not '{_name(value)}'")


def measured(value: Evaluated) -> Number:
    """A number a ``math`` function takes, text refused.

    Raises:
        TypeError: As Python words it, for anything else.
    """
    if isinstance(value, (int, float)):
        return value
    raise TypeError(f"must be real number, not {_name(value)}")
