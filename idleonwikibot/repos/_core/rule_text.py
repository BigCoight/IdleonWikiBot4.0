"""A stored game rule written as a formula a reader can follow.

A repository that publishes a rule's effect publishes its numbers, run from the
rule (:mod:`repos.code_rules`); a page that states the formula as well needs the
rule's text without the engine around it. This prints the expression the facts
pass stored with every term the caller names replaced by its symbol,
``c.asNumber(...)`` dropped, ``Math.max`` written ``max``, ``Math.pow(a, b)`` written ``a^b``, a product written
with ``·`` and a number as a person writes it (``.05`` is ``0.05``).

**A term nobody named is refused**, as :func:`core.logic.run_rule.run_rule`
refuses one nobody bound: a formula printed with ``a.engine.getGameAttribute``
left in it, or with a guessed symbol, would read as the game's.

:func:`level_formula` writes a rule as plain arithmetic of one level ``L``
instead, the form a calculator evaluates: ``pow``, ``max``, ``min``, ``floor``,
``ceil`` and the game's ``Math.round`` as ``jsround``, every number in full.
"""

from __future__ import annotations

import re
from collections.abc import Callable, Mapping, Sequence
from contextvars import ContextVar
from decimal import Decimal
from types import MappingProxyType
from typing import Any

from tree_sitter import Node

from idleonwikibot.core.extract import nodes
from idleonwikibot.core.extract.evaluate_values import parse_number
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.logic.rule_math import CONVERSIONS
from idleonwikibot.core.logic.run_rule import RuleRefused, run_rule
from idleonwikibot.core.logic.term_names import term_name
from idleonwikibot.facts._core.rules import GameRule

__all__ = ["level_formula", "readable"]

#: How each operator is written. ``*`` is a centred dot.
OPERATORS = {"*": "·", "/": "/", "+": "+", "-": "−", "%": "mod", "<": "<", ">": ">"}


def readable(expression: str, symbols: Mapping[str, str]) -> str:
    """``expression`` with each term in ``symbols`` written as its symbol.

    Args:
        symbols: ``term_name`` of a term (``OptionsListAccount[107]``,
            ``NONdummies[47]``, ``this._dummynumber``) to the symbol it is
            printed as.

    Raises:
        RuleRefused: If the expression reads a term ``symbols`` does not name,
            or holds a construct this does not print.
    """
    tree = parse(f"({expression});".encode())
    statement = tree.root_node.named_children[0]
    return _text(statement.named_children[0], symbols, top=True)


def _text(node: Node, symbols: Mapping[str, str], top: bool = False) -> str:
    named = term_name(node)
    if named is not None and named in symbols:
        return symbols[named]
    if node.type == "parenthesized_expression":
        inner = _text(node.named_children[0], symbols, top=top)
        return inner if top or _is_atom(node.named_children[0]) else f"({inner})"
    if node.type == "number":
        return _number(node)
    if node.type == "binary_expression":
        left, right = node.child_by_field_name("left"), node.child_by_field_name("right")
        operator = node.child_by_field_name("operator")
        if left is None or right is None or operator is None:
            raise RuleRefused(f"`{_raw(node)[:80]}` is not a whole binary expression")
        written = OPERATORS.get(_raw(operator))
        if written is None:
            raise RuleRefused(f"`{_raw(operator)}` is not printed")
        return f"{_text(left, symbols)} {written} {_text(right, symbols)}"
    if node.type == "call_expression":
        return _call(node, symbols)
    raise RuleRefused(f"`{_raw(node)[:80]}` is a term nobody named")


def _call(node: Node, symbols: Mapping[str, str]) -> str:
    callee, arguments = node.child_by_field_name("function"), node.child_by_field_name("arguments")
    if callee is None or arguments is None or callee.type != "member_expression":
        raise RuleRefused(f"`{_raw(node)[:80]}` calls no method")
    method = _raw(callee.child_by_field_name("property") or callee)
    receiver = _raw(callee.child_by_field_name("object") or callee)
    if method in CONVERSIONS and len(arguments.named_children) == 1:
        return _text(arguments.named_children[0], symbols)
    if receiver != "Math":
        raise RuleRefused(f"`{term_name(node) or _raw(node)[:80]}` is a term nobody named")
    if method == "pow" and len(arguments.named_children) == 2:
        base, power = (_operand(one, symbols) for one in arguments.named_children)
        return f"{base}^{power}"
    parts = [_text(one, symbols, top=True) for one in arguments.named_children]
    return f"{method}({', '.join(parts)})"


def _operand(node: Node, symbols: Mapping[str, str]) -> str:
    """``node`` written to stand beside ``^``: in parentheses unless it is one term."""
    while node.type == "parenthesized_expression" and node.named_children:
        node = node.named_children[0]
    text = _text(node, symbols, top=True)
    named = term_name(node)
    return text if _is_atom(node) or (named is not None and named in symbols) else f"({text})"


def _is_atom(node: Node) -> bool:
    return node.type in ("number", "identifier", "call_expression", "subscript_expression", "member_expression")


def _number(node: Node) -> str:
    value = parse_number(_raw(node))
    if isinstance(value, float) and value.is_integer():
        return str(int(value))
    return f"{value:g}" if abs(value) >= 1e-4 else repr(value)


def _raw(node: Node) -> str:
    return (node.text or b"").decode("utf-8", "replace")


#: How a calculator spells the game's ``Math`` functions.
FUNCTIONS = {"pow": "pow", "max": "max", "min": "min", "floor": "floor", "ceil": "ceil", "round": "jsround",
             "log": "log"}

#: The game functions a formula writes out as their own body (:func:`level_formula`'s ``helpers``),
#: for the formula being written.
_HELPERS: ContextVar[Mapping[str, GameRule]] = ContextVar("_HELPERS", default=MappingProxyType({}))
#: Whether a test no named term reaches holds, as the rule's own environment runs it
#: (:func:`level_formula`'s ``decide``), for the formula being written.
_DECIDE: ContextVar[Callable[[str], bool] | None] = ContextVar("_DECIDE", default=None)

#: The joins a test is settled through, one side at a time.
LOGICAL = ("||", "&&")

#: The operators written as they are.
ARITHMETIC = ("+", "-", "*", "/", "%")


def level_formula(
    expression: str,
    terms: Mapping[str, str | float],
    inputs: Sequence[str] = (),
    arguments: Sequence[Any] = (),
    others: float | None = None,
    helpers: Mapping[str, GameRule] | None = None,
    decide: Callable[[str], bool] | None = None,
) -> str:
    """``expression`` as plain arithmetic, for one choice of the rule's inputs.

    A choice whose test reads only the inputs is taken (``0 == t ? a : b`` at
    ``t`` 1 is ``b``); an index computed from the inputs is worked out
    (``GamingSprout[25 + t | 0]`` at ``t`` 4 is ``GamingSprout[29]``); an input
    is written as its value. A choice whose test reads the level is written as
    the calculator's own: ``24 < L ? a : b`` is ``ifless(24, L, a, b)``.

    Args:
        terms: ``term_name`` of each term the formula reads to what it is
            written as: ``"L"`` for the level, a number for a constant.
        inputs: The rule's parameter names, as the facts pass stored them.
        arguments: A value per input.
        others: Where given, what every term ``terms`` does not name is
            written as: ``0`` reads a formula with each bonus it reads at none.
        helpers: Game functions written out as their own body where the formula
            calls them, by name without ``_customBlock_`` (``getLOG``, ``Log2``),
            each a one-input rule read from the bundle.
        decide: Where given, how a choice whose test reads no term ``terms`` writes as a symbol
            is taken when its numbers alone cannot settle it (the scene outside the tutorial,
            the character the page stands for): the test's code to whether it holds.

    A choice joined by ``||`` or ``&&`` drops a side the inputs and the numeric
    terms settle: ``tutorial || points < need`` outside the tutorial is a choice on
    ``points < need``.

    Raises:
        RuleRefused: If the formula reads a term ``terms`` does not name, or
            holds anything but arithmetic, ``Math`` calls and those choices.
    """
    tree = parse(f"({expression});".encode())
    bound = dict(zip(inputs, arguments, strict=False))
    node = tree.root_node.named_children[0].named_children[0]
    while node.type == "parenthesized_expression" and node.named_children:
        node = node.named_children[0]
    held, deciding = _HELPERS.set({**_HELPERS.get(), **(helpers or {})}), _DECIDE.set(decide)
    try:
        return _plain(node, terms, bound, others)
    finally:
        _HELPERS.reset(held)
        _DECIDE.reset(deciding)


def _plain(node: Node, terms: Mapping[str, str | float], bound: Mapping[str, Any],
           others: float | None = None) -> str:
    named = _specialised(node, bound) or term_name(node)
    # A term named as the rule writes it, its indexes over the inputs (a page input such as
    # `Research[19][Math.round(2*t)]`), is that term at every choice of the inputs.
    as_written = term_name(node)
    for one in (named, as_written):
        if one is not None and one in terms:
            written = terms[one]
            return written if isinstance(written, str) else _full(written)
    kind = node.type
    if kind == "parenthesized_expression":
        return f"({_plain(node.named_children[0], terms, bound, others)})"
    if kind == "sequence_expression":
        return _sequence(node, terms, bound, others)
    if kind == "number":
        return _full(parse_number(_raw(node)))
    if kind == "identifier" and _raw(node) in bound:
        return _full(bound[_raw(node)])
    if kind == "ternary_expression":
        test = node.child_by_field_name("condition")
        yes, no = node.child_by_field_name("consequence"), node.child_by_field_name("alternative")
        if yes is None or no is None:
            raise RuleRefused(f"`{_raw(node)[:80]}` has no branch to take")
        test = _settled(test, terms, bound)
        try:
            return _plain(yes if _holds(test, bound, terms) else no, terms, bound, others)
        except RuleRefused:
            if test is None or test.type != "binary_expression":
                raise
        return _choice(test, _plain(yes, terms, bound, others), _plain(no, terms, bound, others),
                       terms, bound, others)
    if kind == "unary_expression" and _raw(node).startswith("-"):
        return f"(0 - {_plain(node.named_children[0], terms, bound, others)})"
    if kind == "binary_expression":
        left, right = node.child_by_field_name("left"), node.child_by_field_name("right")
        operator = node.child_by_field_name("operator")
        if left is None or right is None or operator is None or _raw(operator) not in ARITHMETIC:
            raise RuleRefused(f"`{_raw(node)[:80]}` is not arithmetic")
        return f"{_plain(left, terms, bound, others)} {_raw(operator)} {_plain(right, terms, bound, others)}"
    if kind == "call_expression":
        callee, arguments = node.child_by_field_name("function"), node.child_by_field_name("arguments")
        if callee is not None and arguments is not None and callee.type == "member_expression":
            method = _raw(callee.child_by_field_name("property") or callee)
            receiver = _raw(callee.child_by_field_name("object") or callee)
            if method in CONVERSIONS and len(arguments.named_children) == 1:
                return _plain(arguments.named_children[0], terms, bound, others)
            if receiver == "Math" and method in FUNCTIONS:
                parts = [_plain(one, terms, bound, others) for one in arguments.named_children]
                return f"{FUNCTIONS[method]}({', '.join(parts)})"
            helper = _HELPERS.get().get(method.removeprefix("_customBlock_"))
            if helper is not None and len(arguments.named_children) == len(helper.inputs) == 1:
                given = _plain(arguments.named_children[0], terms, bound, others)
                return f"({level_formula(helper.expression, {helper.inputs[0]: f'({given})'})})"
    if named is not None and others is not None:
        return _full(others)
    raise RuleRefused(f"`{named or _raw(node)[:80]}` is a term nobody named")


def _sequence(node: Node, terms: Mapping[str, str | float], bound: Mapping[str, Any],
              others: float | None) -> str:
    """A run of assignments and the value after them: each assigned name is the formula it was given.

    ``e = DNSM, s = max(..), e.h.Held = s, f(e.h.Held)`` reads ``DNSM.h.Held`` as ``max(..)``. A name
    assigned another term only (``e = DNSM``) stands for that term.
    """
    *effects, last = node.named_children
    held: dict[str, str | float] = dict(terms)
    aliases: dict[str, str] = {}
    for one in effects:
        target, value = one.child_by_field_name("left"), one.child_by_field_name("right")
        if one.type != "assignment_expression" or target is None or value is None:
            raise RuleRefused(f"`{_raw(one)[:80]}` is not an assignment")
        name = _specialised(target, bound)
        if name is None:
            raise RuleRefused(f"`{_raw(target)[:80]}` is an assignment to something unnamed")
        head = name.split(".", 1)[0]
        if head in aliases:
            name = aliases[head] + name[len(head):]
        stands = _specialised(value, bound)
        try:
            held[name] = f"({_plain(value, held, bound, None)})"
        except RuleRefused:
            if stands is None or not re.fullmatch(r'[\w.]*getGameAttribute\("\w+"\)', _raw(value)):
                raise
            aliases[name] = stands
    return _plain(last, held, bound, others)


def _choice(test: Node, yes: str, no: str, terms: Mapping[str, str | float], bound: Mapping[str, Any],
            others: float | None) -> str:
    """A choice on a test of the level, as the calculator writes it."""
    left, right = test.child_by_field_name("left"), test.child_by_field_name("right")
    operator = test.child_by_field_name("operator")
    if left is None or right is None or operator is None:
        raise RuleRefused(f"`{_raw(test)[:80]}` is not a test")
    a, b = _plain(left, terms, bound, others), _plain(right, terms, bound, others)
    shapes = {"<": (a, b, yes, no), ">": (b, a, yes, no), ">=": (a, b, no, yes), "<=": (b, a, no, yes)}
    op = _raw(operator)
    known = _decided(a, b, op)
    if known is not None:
        return yes if known else no
    if op in shapes:
        x, y, then, other = shapes[op]
        return f"ifless({x}, {y}, {then}, {other})"
    if op in ("==", "==="):
        return f"ifequal({a}, {b}, {yes}, {no})"
    raise RuleRefused(f"`{_raw(test)[:80]}` is not a test the calculator writes")


def _decided(a: str, b: str, op: str) -> bool | None:
    """A test of two numbers, worked out; None where either side is not a number."""
    try:
        x, y = float(a), float(b)
    except ValueError:
        return None
    tests = {"<": x < y, ">": x > y, ">=": x >= y, "<=": y >= x, "==": x == y, "===": x == y,
             "!=": x != y, "!==": x != y}
    return tests.get(op)


def _holds(test: Node | None, bound: Mapping[str, Any], terms: Mapping[str, str | float] | None = None) -> bool:
    if test is None:
        raise RuleRefused("a choice has no test")
    numbers = {name: value for name, value in (terms or {}).items() if not isinstance(value, str)}
    try:
        return bool(run_rule(_raw(test), tuple(bound), tuple(bound.values()), numbers))
    except RuleRefused:
        decide = _DECIDE.get()
        symbols = {name for name, value in (terms or {}).items() if isinstance(value, str)}
        if decide is None or any(term_name(one) in symbols for one in nodes.every_node(test)):
            raise
        return decide(_raw(test))


def _settled(test: Node | None, terms: Mapping[str, str | float], bound: Mapping[str, Any]) -> Node | None:
    """``test`` without a ``||`` side known false or a ``&&`` side known true."""
    while test is not None and test.type == "parenthesized_expression" and test.named_children:
        test = test.named_children[0]
    if test is None or test.type != "binary_expression":
        return test
    operator = test.child_by_field_name("operator")
    joined = _raw(operator) if operator is not None else ""
    if joined not in LOGICAL:
        return test
    left, right = test.child_by_field_name("left"), test.child_by_field_name("right")
    for side, other in ((left, right), (right, left)):
        try:
            known = _holds(side, bound, terms)
        except RuleRefused:
            # Probe: a side that cannot be settled stays in the test.
            continue
        if known == (joined == "&&"):
            return _settled(other, terms, bound)
    return test


def _specialised(node: Node, bound: Mapping[str, Any]) -> str | None:
    """``term_name`` of ``node``, its indexes worked out from the inputs.

    A text field of a named row is named too: ``("" + h.string(row)).split("|")[1]``
    is ``<row>.split("|")[1]``.
    """
    while True:
        while node.type == "parenthesized_expression" and node.named_children:
            node = node.named_children[0]
        if node.type == "binary_expression" and _raw(node.child_by_field_name("left") or node) == '""':
            node = node.child_by_field_name("right") or node
            continue
        if node.type != "call_expression":
            break
        callee, arguments = node.child_by_field_name("function"), node.child_by_field_name("arguments")
        method = _raw(callee.child_by_field_name("property") or callee) if callee is not None else ""
        if method == "split" and callee is not None and arguments is not None:
            receiver = callee.child_by_field_name("object")
            owner = _specialised(receiver, bound) if receiver is not None else None
            parts = ",".join(_raw(one) for one in arguments.named_children)
            return None if owner is None else f"{owner}.split({parts})"
        if method not in CONVERSIONS or arguments is None or len(arguments.named_children) != 1:
            break
        node = arguments.named_children[0]
    if node.type != "subscript_expression":
        return term_name(node)
    target, index = node.child_by_field_name("object"), node.child_by_field_name("index")
    if target is None or index is None:
        return None
    owner = _specialised(target, bound)
    if owner is None:
        return None
    if index.type == "number":
        return f"{owner}[{_full(parse_number(_raw(index)))}]"
    try:
        value = run_rule(_raw(index), tuple(bound), tuple(bound.values()))
    except RuleRefused:
        # Probe: an index that cannot be run leaves the term unspecialised.
        return None
    return f"{owner}[{_full(value)}]"


def _full(value: Any) -> str:
    """A number written out in full, as a calculator reads it: no exponent."""
    number = float(value)
    if number.is_integer():
        return str(int(number))
    return format(Decimal(repr(number)), "f")
