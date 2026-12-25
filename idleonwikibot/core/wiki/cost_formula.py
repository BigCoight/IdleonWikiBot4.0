"""Cost formulas in the GameCalculator gadget's formula language.

A data-page row that the wiki's calculators price publishes its cost rule as one
expression over ``L``, the level being bought from:
``"L + (8 + L) * pow(1.025, L)"`` for an Upgrade Vault upgrade. The gadget
evaluates it at a reader's level (``atlevel``) and sums it over levels
(``sumlevels``). This module writes such an expression and evaluates it the
same way, so a total the bot publishes is that expression summed: a table and
its calculator cannot disagree.

The language is the gadget's, and only this much of it:

- numbers written out in full -- the gadget reads no exponent, so ``1e7`` is
  ``10000000`` -- and a negative one as ``(0 - x)``;
- ``+ - * / %``, parentheses and ``L``, and the page inputs of
  :data:`PAGE_INPUTS`: a value the player sets once for the page (the
  Clamworks' promotion) in a page field of that name, which the gadget reads by
  name from every table on the page;
- ``pow``, ``floor``, ``ceil``, ``max``, ``min`` and ``jsround``, which is the
  game's ``Math.round``: halves go up. The gadget's ``round`` takes halves away
  from zero, which differs below zero, so a formula from the game's code uses
  ``jsround``;
- ``ifless(a, b, then, else)``: ``then`` where ``a`` is below ``b`` and not
  equal to it within the last bit, else ``else`` (the game floors a price below
  a million and leaves a larger one whole); ``ifequal(a, b, then, else)``:
  ``then`` where they are equal within the last bit;
- ``log``, the natural logarithm, from which the game's own ``getLOG`` (÷
  2.30259) and ``Log2`` are written out.

Anything else is refused when the formula is read, not when it is evaluated:
a formula that fails here would fail on every page that prices from it.
"""

from __future__ import annotations

import ast
import math
from collections.abc import Callable, Collection, Mapping

from idleonwikibot.core.wiki.numbers import exact


def _less(a: float, b: float) -> bool:
    """``ifless``'s test: below, and not equal within the last bit."""
    return a < b and not math.isclose(a, b, rel_tol=2.3e-16)


def _equal(a: float, b: float) -> bool:
    """``ifequal``'s test: equal within the last bit."""
    return math.isclose(a, b, rel_tol=2.3e-16, abs_tol=0)


#: The gadget's functions a cost formula may call, as Python evaluates them: as
#: JavaScript's ``Math`` does, a NaN or infinity passes through rather than raising.
_FUNCTIONS: dict[str, Callable[..., float]] = {
    "pow": lambda a, b: _power(a, b),
    "floor": lambda x: math.floor(x) if math.isfinite(x) else x,
    "ceil": lambda x: math.ceil(x) if math.isfinite(x) else x,
    "max": max,
    "min": min,
    "jsround": lambda x: math.floor(x + 0.5),
    "ifless": lambda a, b, then=1.0, other=0.0: then if _less(a, b) else other,
    "ifequal": lambda a, b, then=1.0, other=0.0: then if _equal(a, b) else other,
    "log": lambda x: math.log(x) if x > 0 else (-math.inf if x == 0 else math.nan),
}

#: The functions that choose between their last two arguments by a test of the first two, and the test.
_CHOICES: dict[str, Callable[[float, float], bool]] = {"ifless": _less, "ifequal": _equal}

#: The page fields a formula may read besides ``L``, each a value a page asks the
#: reader for once: a page that publishes a formula naming one draws its box.
PAGE_INPUTS = ("promotion", "crownmulti", "masterySalty", "masterySpicy", "masterySweet", "masterySour",
               "masterySavory", "masteryLadles", "masteryCookingLv", "masteryCakeLv", "masteryRibbons",
               "masteryRank", "gambitPoints", "divinityPts", "activeKills", "timeElapsed", "transmuteLevel",
               "allEfficiency", "miningEfficiency", "choppingEfficiency", "totalStr", "totalAgi", "totalWis")

#: Sums longer than this are refused, as the gadget refuses them (NaN).
MOST_LEVELS = 1_000_000


def _power(base: float, exponent: float) -> float:
    """``Math.pow``: an overflow is infinity and a negative base to a fraction NaN, as
    JavaScript gives, not an error."""
    try:
        return math.pow(base, exponent)
    except OverflowError:
        return math.inf
    except ValueError:
        return math.nan


def number(value: float) -> str:
    """``value`` as the gadget reads a number: in full, a negative in brackets.

    ``1e7`` is written ``10000000`` and ``2.5e-05`` ``0.000025``; a whole float
    loses its ``.0``.
    """
    if not math.isfinite(value):
        raise ValueError(f"a cost formula holds no {value}")
    text = repr(float(value))
    if "e" in text or "E" in text:
        text = format(float(value), "f") if abs(value) >= 1 else format(float(value), ".20f")
    if "." in text:
        text = text.rstrip("0").rstrip(".")
    return f"(0 - {text[1:]})" if text.startswith("-") else text


def _checked(formula: str, given: Collection[str] = ()) -> ast.expr:
    """The parsed formula, or ``ValueError`` naming what the gadget would not read; ``given`` are
    names the caller sets besides :data:`PAGE_INPUTS`."""
    tree = ast.parse(formula, mode="eval").body
    for node in ast.walk(tree):
        if isinstance(node, ast.Call):
            if not isinstance(node.func, ast.Name) or node.func.id not in _FUNCTIONS or node.keywords:
                raise ValueError(f"{formula!r}: the gadget has no function {ast.unparse(node.func)}")
        elif isinstance(node, ast.Name):
            if node.id != "L" and node.id not in _FUNCTIONS and node.id not in PAGE_INPUTS and node.id not in given:
                raise ValueError(f"{formula!r}: {node.id} is neither L nor a page input")
        elif isinstance(node, ast.Constant):
            if not isinstance(node.value, (int, float)) or isinstance(node.value, bool):
                raise ValueError(f"{formula!r}: {node.value!r} is not a number")
            if "e" in ast.get_source_segment(formula, node).lower():  # type: ignore[union-attr]
                raise ValueError(f"{formula!r}: the gadget reads no exponent")
        elif isinstance(node, ast.BinOp):
            if not isinstance(node.op, (ast.Add, ast.Sub, ast.Mult, ast.Div, ast.Mod)):
                raise ValueError(f"{formula!r}: the gadget has no {type(node.op).__name__}")
        elif isinstance(node, ast.UnaryOp):
            if not isinstance(node.op, ast.USub):
                raise ValueError(f"{formula!r}: the gadget has no {type(node.op).__name__}")
        elif not isinstance(node, (ast.Load, ast.operator, ast.unaryop)):
            raise ValueError(f"{formula!r}: the gadget does not read {type(node).__name__}")
    return tree


def _value(node: ast.expr, names: Mapping[str, float]) -> float:
    if isinstance(node, ast.Constant):
        assert isinstance(node.value, int | float)
        return float(node.value)
    if isinstance(node, ast.Name):
        if node.id not in names:
            raise ValueError(f"no value for the page input {node.id}")
        return names[node.id]
    if isinstance(node, ast.UnaryOp):
        return -_value(node.operand, names)
    if isinstance(node, ast.Call):
        assert isinstance(node.func, ast.Name)
        return float(_FUNCTIONS[node.func.id](*(_value(arg, names) for arg in node.args)))
    assert isinstance(node, ast.BinOp)
    left, right = _value(node.left, names), _value(node.right, names)
    if isinstance(node.op, ast.Add):
        return left + right
    if isinstance(node.op, ast.Sub):
        return left - right
    if isinstance(node.op, ast.Mult):
        return left * right
    if isinstance(node.op, ast.Div):
        return left / right if right else math.copysign(math.inf, left) if left else math.nan
    return math.fmod(left, right) if right else math.nan


def geometric(first: float, growth: float) -> str:
    """``first * growth^L``: a price that grows by ``growth`` a level."""
    return check(f"{number(first)} * pow({number(growth)}, L)")


def floored_below(rule: str, limit: float) -> str:
    """``rule`` floored where it is below ``limit`` and whole above it, as the game prices."""
    return check(f"ifless({rule}, {number(limit)}, floor({rule}), {rule})")


def level_plus(base: float, growth: float, times: float = 1) -> str:
    """``(L + (base + L) * growth^L) * times``: a level's price that grows with the
    level and by ``growth`` a level, the shape of the Upgrade Vault's and the
    masterclass books' (Grimoire, Tesseract) upgrades. ``times`` is left out at 1.
    """
    rule = f"L + ({number(base)} + L) * pow({number(growth)}, L)"
    return check(rule if times == 1 else f"({rule}) * {number(times)}")


def folded(formula: str) -> str:
    """``formula`` with each part that reads no name worked out, and ``x * 1``, ``x / 1``,
    ``x + 0``, ``x - 0``, ``0 * x``, ``pow(x, 1)``, ``pow(x, 0)`` and ``pow(1, x)`` written as their value;
    an ``ifless`` or ``ifequal`` whose test reads no name is the branch it takes.

    The value is unchanged for every finite input; a rule written with each bonus at none
    (``1 / (1 + 0 / 100) * x``) folds to ``x``. Names are kept as they are, so a formula
    shown to a reader (over ``level`` or ``Multikill``) folds too.
    """
    return ast.unparse(_fold(ast.parse(formula, mode="eval").body))


def one_over(formula: str) -> str:
    """One over ``formula``: a chance written as its tries. ``1 / x`` gives ``x`` itself, so no rounding is
    added by dividing twice."""
    node = ast.parse(folded(formula), mode="eval").body
    if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div) and _known(node.left) == 1:
        return ast.unparse(node.right)
    return folded(f"1 / ({formula})")


def _constant(value: float) -> ast.expr:
    """A number as a node that unparses the way the gadget reads it (:func:`number`)."""
    return ast.Name(id=number(value), ctx=ast.Load())


def _known(node: ast.expr) -> float | None:
    """The value of a node :func:`_fold` worked out, or None where it reads a name."""
    if isinstance(node, ast.Constant) and isinstance(node.value, int | float):
        return float(node.value)
    if isinstance(node, ast.Name) and not node.id.isidentifier():
        return float(node.id.replace("(0 - ", "-").rstrip(")"))
    return None


def _fold(node: ast.expr) -> ast.expr:
    if isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.USub):
        operand = _fold(node.operand)
        value = _known(operand)
        return _constant(-value) if value is not None else ast.UnaryOp(op=node.op, operand=operand)
    if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
        args = [_fold(arg) for arg in node.args]
        values = [_known(arg) for arg in args]
        if node.func.id in _FUNCTIONS and all(value is not None for value in values):
            return _constant(float(_FUNCTIONS[node.func.id](*values)))
        if (test := _CHOICES.get(node.func.id)) is not None:
            match args, values:
                case [_, _, then, other], [float() as first, float() as second, _, _]:
                    return then if test(first, second) else other
                case _:
                    pass
        if node.func.id == "pow" and len(args) == 2 and values[1] in (0.0, 1.0):
            return _constant(1) if values[1] == 0 else args[0]
        if node.func.id == "pow" and len(args) == 2 and values[0] == 1.0:
            return _constant(1)
        return ast.Call(func=node.func, args=args, keywords=[])
    if isinstance(node, ast.BinOp):
        left, right = _fold(node.left), _fold(node.right)
        a, b = _known(left), _known(right)
        if a is not None and b is not None:
            return _constant(_value(ast.BinOp(left=ast.Constant(a), op=node.op, right=ast.Constant(b)), {}))
        if isinstance(node.op, ast.Mult):
            if a == 0 or b == 0:
                return _constant(0)
            if a == 1 or b == 1:
                return right if a == 1 else left
        if isinstance(node.op, ast.Div) and b == 1:
            return left
        if isinstance(node.op, ast.Add) and (a == 0 or b == 0):
            return right if a == 0 else left
        if isinstance(node.op, ast.Sub) and b == 0:
            return left
        return ast.BinOp(left=left, op=node.op, right=right)
    return node


def check(formula: str) -> str:
    """``formula`` unchanged, once the gadget is known to read every part of it.

    Raises:
        ValueError: a function, name, number form or operator the gadget lacks.
    """
    _checked(formula)
    return formula


def at(formula: str, level: float, inputs: Mapping[str, float] | None = None) -> float:
    """The formula with ``L`` at ``level`` and each page input at ``inputs``': the gadget's ``atlevel``.
    A name ``inputs`` gives is read as a page input whether or not the gadget lists it.

    Raises:
        ValueError: The formula reads a page input ``inputs`` does not give.
    """
    return _value(_checked(formula, set(inputs or {})), {**(inputs or {}), "L": level})


def total(formula: str, start: int, stop: int, inputs: Mapping[str, float] | None = None) -> float:
    """The formula summed with ``L`` from ``start`` to ``stop - 1``: the gadget's ``sumlevels``.

    Summed level by level in order, as the gadget sums, so the two agree to the last bit.

    Raises:
        ValueError: more than :data:`MOST_LEVELS` levels, which the gadget refuses.
    """
    if stop - start > MOST_LEVELS:
        raise ValueError(f"{stop - start} levels is more than the gadget sums")
    tree = _checked(formula)
    summed = 0.0
    for level in range(start, stop):
        summed += _value(tree, {**(inputs or {}), "L": level})
    return summed


#: The gadget's operators as the wiki's formulas write them, and how tightly each binds.
_WRITTEN_OPERATORS: dict[type[ast.operator], tuple[str, int]] = {
    ast.Add: ("+", 1), ast.Sub: ("-", 1), ast.Mult: ("*", 2), ast.Div: ("/", 2),
}


def notation(formula: str, named: Mapping[str, str] | None = None, counter: str = "Level") -> str:
    """A formula in the gadget's language written as the wiki writes formulas: ``floor(Rank / 3)``.

    ``L`` is ``counter``; ``jsround`` of these whole-number sums is left out; a division by 1
    is the number itself; ``sumlevels(0, L, f)`` is the sum of ``f`` over every count below,
    ``f`` named by ``named`` (formula to words) where it is another output.

    Raises:
        ValueError: For a part of the formula it has no words for.
    """
    known = {ast.unparse(ast.parse(key, mode="eval").body): name for key, name in (named or {}).items()}
    return _written(ast.parse(formula, mode="eval").body, 0, known, counter)


def _written(node: ast.expr, binding: int, named: Mapping[str, str], counter: str) -> str:
    def again(one: ast.expr, strength: int = 0) -> str:
        return _written(one, strength, named, counter)

    if isinstance(node, ast.Name):
        return counter if node.id == "L" else node.id
    if isinstance(node, ast.Constant):
        return f"{node.value:g}" if isinstance(node.value, float) else str(node.value)
    if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
        name, args = node.func.id, node.args
        if name == "floor":
            inner = again(args[0])
            return inner if inner == counter else f"floor({inner})"
        if name == "jsround":
            return again(args[0], binding)
        if name == "sumlevels":
            summed = named.get(ast.unparse(args[2]), again(args[2]))
            return f"{summed}, summed over {counter}s {again(args[0])} to {counter} - 1"
        return f"{name}({', '.join(again(one) for one in args)})"
    if isinstance(node, ast.BinOp) and type(node.op) in _WRITTEN_OPERATORS:
        if isinstance(node.op, ast.Div) and isinstance(node.right, ast.Constant) and node.right.value == 1:
            return again(node.left, binding)
        sign, strength = _WRITTEN_OPERATORS[type(node.op)]
        # A sum or product reads the same however it is grouped; a difference or quotient does not.
        grouped = (isinstance(node.op, ast.Add | ast.Mult) and type(node.right) is ast.BinOp
                   and type(node.right.op) is type(node.op))
        text = f"{again(node.left, strength)} {sign} {again(node.right, strength if grouped else strength + 1)}"
        return f"({text})" if strength < binding else text
    raise ValueError(f"no words for {ast.unparse(node)}")


def gem_cost_formula(cost: float, step: float) -> str | None:
    """The price of the next purchase with ``L`` bought: the game's ``GemCost``, ``round(L × step + cost)``, in
    the calculator gadget's language; None where the price does not climb."""
    return check(f"jsround(L * {number(step)} + {number(cost)})") if step else None


#: Bold, in wikitext.
BOLD = "'" * 3


def price_lines(cost: int, increment: int, final: int | None, total: int | None) -> str:
    """A purchase's price as lines: its base, the increment and the last purchase's price where the price
    climbs, and the price of every purchase where the count is limited."""
    out = [f"{BOLD}Base:{BOLD} {exact(cost)}"]
    if increment > 0:
        out.append(f"{BOLD}Increment:{BOLD} {exact(increment)}")
        if final:
            out.append(f"{BOLD}Final:{BOLD} {exact(final)}")
    if total:
        out.append(f"{BOLD}Total:{BOLD} {exact(total)}")
    return "<br/>".join(out)
