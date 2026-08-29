"""Evaluate one expression tree, and name the reads inside it.

Both sides of the value check produce the same shape of tree -- the page's
parser and the bundle's -- so one evaluator serves both, and the two cannot
disagree about what `%` means or which way `<=` points.

A **leaf** is anything this cannot compute: a read of the save, a call to one
of the game's bonus functions, an input. Its value comes from the environment,
keyed by :func:`signature`, which is a canonical spelling of the subtree. That
key is the only place the two sides have to meet: the bundle's
``getGameAttribute("Spelunk")[5]`` and the page's ``save.Spelunk[5]`` both
reduce to ``save.Spelunk[5]`` and so draw the same number.
"""

from __future__ import annotations

import math
from collections.abc import Callable
from typing import Any

from idleonwikibot.core.tools.checks.value_page import MATHS


class Undecidable(Exception):
    """The expression cannot be given a value under this environment."""


def signature(node: Any) -> str:
    """A canonical spelling of a subtree, used as its key in the environment."""
    kind = node[0]
    if kind == "number":
        value = node[1]
        return str(int(value)) if float(value).is_integer() else repr(value)
    if kind == "text":
        return f'"{node[1]}"'
    if kind == "name":
        return str(node[1])
    if kind == "member":
        return f"{signature(node[1])}.{node[2]}"
    if kind == "index":
        return f"{signature(node[1])}[{signature(node[2])}]"
    if kind == "call":
        inside = ", ".join(signature(one) for one in node[2])
        return f"{signature(node[1])}({inside})"
    if kind == "probe":
        return f"probe({signature(node[1])})"
    if kind == "in":
        return f"{signature(node[1])} in {signature(node[2])}"
    if kind == "list":
        return "[" + ", ".join(signature(one) for one in node[1]) + "]"
    if kind == "negate":
        return f"-{signature(node[1])}"
    if kind == "not":
        return f"not {signature(node[1])}"
    if kind in ("and", "or"):
        return f"({signature(node[1])} {kind} {signature(node[2])})"
    if kind == "arith":
        return f"({signature(node[2])} {node[1]} {signature(node[3])})"
    if kind == "compare":
        return f"({signature(node[2])} {node[1]} {signature(node[3])})"
    if kind == "if":
        return (
            f"(if {signature(node[1])} then {signature(node[2])}"
            f" else {signature(node[3])})"
        )
    raise Undecidable(f"cannot name {kind}")


def leaves(node: Any, found: set[str]) -> None:
    """Every signature this tree will ask the environment for."""
    kind = node[0]
    if kind in ("number", "text"):
        return
    if kind == "name":
        found.add(signature(node))
        return
    if kind == "call" and node[1][0] == "name" and node[1][1] in MATHS:
        for one in node[2]:
            leaves(one, found)
        return
    if kind in ("member", "index", "call", "probe"):
        found.add(signature(node))
        return
    if kind == "in":
        if node[2][0] != "list":
            found.add(signature(node))
            return
        leaves(node[1], found)
        for one in node[2][1]:
            leaves(one, found)
        return
    if kind == "list":
        for one in node[1]:
            leaves(one, found)
        return
    for child in node[1:]:
        if isinstance(child, tuple):
            leaves(child, found)


def truthy(value: Any) -> bool:
    if isinstance(value, bool):
        return value
    if isinstance(value, (int, float)):
        return value != 0
    return bool(value)


def evaluate(
    node: Any,
    env: dict[str, Any],
    resolve: Callable[[Any], str] = signature,
) -> Any:
    """One tree's value under one environment.

    Args:
        node: The expression.
        env: What each leaf reads. A plain dict raises for a key it does not
            hold; :class:`core.tools.checks.statements.Store` draws one instead.
        resolve: How a leaf is turned into its key. The default spells the
            subtree; the statement runner passes one that evaluates subscripts
            first, so ``save.X[r]`` is a different slot on every turn of a loop.
    """
    kind = node[0]
    if kind == "number":
        return float(node[1])
    if kind == "text":
        return str(node[1])
    if kind == "list":
        return tuple(evaluate(one, env, resolve) for one in node[1])
    if kind == "call" and node[1][0] == "name" and node[1][1] in MATHS:
        arguments = [evaluate(one, env, resolve) for one in node[2]]
        try:
            return float(MATHS[node[1][1]](*arguments))
        except (TypeError, ValueError, OverflowError, ZeroDivisionError) as problem:
            raise Undecidable(str(problem)) from problem
    if kind in ("name", "member", "index", "call", "probe"):
        return _read(resolve(node), env)
    if kind == "in":
        if node[2][0] != "list":
            return _read(resolve(node), env)
        return evaluate(node[1], env, resolve) in evaluate(node[2], env, resolve)
    if kind == "negate":
        return -_number(evaluate(node[1], env, resolve))
    if kind == "not":
        return not truthy(evaluate(node[1], env, resolve))
    if kind == "and":
        return truthy(evaluate(node[1], env, resolve)) and truthy(evaluate(node[2], env, resolve))
    if kind == "or":
        return truthy(evaluate(node[1], env, resolve)) or truthy(evaluate(node[2], env, resolve))
    if kind == "if":
        chosen = node[2] if truthy(evaluate(node[1], env, resolve)) else node[3]
        return evaluate(chosen, env, resolve)
    if kind == "arith":
        return arith(node[1], evaluate(node[2], env, resolve), evaluate(node[3], env, resolve))
    if kind == "compare":
        return _compare(node[1], evaluate(node[2], env, resolve), evaluate(node[3], env, resolve))
    raise Undecidable(f"cannot evaluate {kind}")


def _read(key: str, env: dict[str, Any]) -> Any:
    """The environment's value for a key.

    Asked for rather than tested for. A plain dict raises `KeyError` for a key
    it has not got, which is the old behaviour; a store that draws values
    lazily answers through `__missing__`, which a `key not in env` test would
    have skipped past.
    """
    try:
        return env[key]
    except KeyError as missing:
        raise Undecidable(f"no value for {key}") from missing


def _number(value: Any) -> float:
    """A value as arithmetic sees it, the way the game's `asNumber` does.

    The game spells most of its own table entries as strings -- `"1"`,
    `"300000"` -- and every read of one for arithmetic goes through `asNumber`.
    Coercing at the *read* instead looked equivalent and was not: it turned
    `"1"` into `1.0` before a comparison, so `"1" == CustomLists.X[4]` went
    false where the game's went true, and `Holes.BuildCost` returned 50 where
    the game returned 6.
    """
    if isinstance(value, bool):
        return 1.0 if value else 0.0
    if isinstance(value, (int, float)):
        return float(value)
    if isinstance(value, str):
        try:
            return float(value)
        except ValueError:
            raise Undecidable(f"not a number: {value!r}") from None
    raise Undecidable(f"not a number: {value!r}")


def _equal(left: Any, right: Any) -> bool:
    """`==` as JavaScript means it, which is what the compiled game uses.

    A string and a number are compared as numbers -- `"1" == 1` is true there
    and false in Python -- and two strings are compared as strings. The game's
    tables spell numbers as strings, so this is not an edge case: it decided
    which branch `Holes.BuildCost` took, and the wrong one returned 50 where the
    game returned 6.
    """
    if isinstance(left, str) != isinstance(right, str):
        try:
            return _number(left) == _number(right)
        except Undecidable:
            return False
    return bool(left == right)


def arith(operator: str, left: Any, right: Any) -> Any:
    """One binary operator, the game's way.

    Public because the statement runner needs it too: `x += 1` has to add
    exactly as `x = x + 1` does, and a second implementation of `+` is a second
    chance to get string concatenation wrong.
    """
    # The game concatenates with `+` as well as adding with it, and the two
    # sides agree on which is which only when both operands are the same kind.
    if operator == "+" and (isinstance(left, str) or isinstance(right, str)):
        return f"{left}{right}"
    a, b = _number(left), _number(right)
    if operator == "+":
        return a + b
    if operator == "-":
        return a - b
    if operator == "*":
        return a * b
    if operator in ("/", "%"):
        if b == 0:
            raise Undecidable("division by zero")
        return a / b if operator == "/" else math.fmod(a, b)
    raise Undecidable(f"operator {operator}")


def _compare(operator: str, left: Any, right: Any) -> bool:
    if operator in ("==", "!="):
        same = _equal(left, right)
        return same if operator == "==" else not same
    a, b = _number(left), _number(right)
    if operator == "<":
        return a < b
    if operator == "<=":
        return a <= b
    if operator == ">":
        return a > b
    if operator == ">=":
        return a >= b
    raise Undecidable(f"comparison {operator}")
