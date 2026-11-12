"""The small readings the comparison makes of an expression: its cases, terms and factors, its calls, its key and text, and what a rule states about it."""

from __future__ import annotations

import re
from collections.abc import Mapping
from dataclasses import dataclass, field
from functools import cache
from typing import TYPE_CHECKING

from idleonwikibot.core.diff import fragment_nodes
from idleonwikibot.core.diff.fragment_nodes import (
    Binary,
    Call,
    Negated,
    Node,
    Number,
    Reference,
)
from idleonwikibot.core.logic.tokens import _render, _tokens
from idleonwikibot.repos._core.overrides import load

if TYPE_CHECKING:
    from idleonwikibot.core.diff.term_edit import TermEdit
from idleonwikibot.core.diff.structure.parse import (
    Case,
    Choice,
    Statement,
    _canonical,
    expression,
    statements,
)

#: A multiplier the game's text states, `1.20X CLASS EXP`.
_STATED_FACTOR = re.compile(r"(\d+(?:\.\d+)?)\s*X\b")


# ----------------------------------------------------------------------
# helpers


def _cases(cases: tuple[Case, ...]) -> dict[str, tuple[str, tuple[Statement, ...]]]:
    """Each atomic case of a chain, a condition joined with `or` split up,
    keyed by its canonical text and holding the text as written and its body."""
    found: dict[str, tuple[str, tuple[Statement, ...]]] = {}
    for case in cases:
        for atom in _atoms(case.condition):
            found.setdefault(_canonical(atom), (atom, case.body))
    return found


def _atoms(condition: str) -> list[str]:
    if not condition:
        return [""]
    tokens, depth, parts, start = _tokens(condition), 0, [], 0
    for at, token in enumerate(tokens):
        if token in "([":
            depth += 1
        elif token in ")]":
            depth -= 1
        elif token == "or" and depth == 0:
            parts.append(_render(tokens[start:at]))
            start = at + 1
    parts.append(_render(tokens[start:]))
    return parts


def _same_body(a: tuple[Statement, ...], b: tuple[Statement, ...]) -> bool:
    return [_canonical(one.text) for one in _flat(a)] == [_canonical(one.text) for one in _flat(b)]


def _flat(body: tuple[Statement, ...]) -> list[Statement]:
    found: list[Statement] = []
    for one in body:
        found.append(one)
        for case in one.cases:
            found += _flat(case.body)
    return found


def _addends(node: Node) -> list[tuple[str, Node]]:
    return _signed(node, "+")


def _signed(node: Node, sign: str) -> list[tuple[str, Node]]:
    if isinstance(node, Binary) and node.operator in ("+", "-"):
        right = sign if node.operator == "+" else ("-" if sign == "+" else "+")
        return _signed(node.left, sign) + _signed(node.right, right)
    return [(sign, node)]


def _factors(node: Node, op: str = "*", spine: bool = True) -> list[tuple[str, Node]]:
    """A product's factors. A `/` splits only along the left spine: the
    right of a `*` holding `b / c` is the one factor `(b / c)`."""
    if isinstance(node, Binary) and node.operator == "*":
        return _factors(node.left, op, spine) + _factors(node.right, "*", False)
    if isinstance(node, Binary) and node.operator == "/" and spine:
        return _factors(node.left, op, spine) + [("/", node.right)]
    return [(op, node)]


def _sided(kind: str, text: str, told: str) -> TermEdit:
    """An edit whose fragment sits on the side its kind says: removed before, added after."""
    from idleonwikibot.core.diff.term_edit import TermEdit

    if kind == "removed":
        return TermEdit(kind, before=text, told=told)
    return TermEdit(kind, after=text, told=told)


def _wrapper(outer: Node, inner: Node) -> tuple[str, Node] | None:
    """What `outer` does to the expression it holds, and that expression.

    `round(x)` is a rounding of `x`; `max(1, x)` a floor of 1 on it, `min(15, x)`
    a cap of 15. None where `outer` is no such wrapper, or where `inner` is the
    same kind of call (a `floor` that became a `ceil` is a retune, not a wrap).
    """
    if not isinstance(outer, Call) or outer.name not in fragment_nodes.ARITHMETIC:
        return None
    if isinstance(inner, Call) and (
        inner.name == outer.name
        or {inner.name, outer.name} <= {"floor", "ceil", "round"}
    ):
        return None
    if len(outer.args) == 1:
        return f"`{outer.name}`", outer.args[0]
    if outer.name in ("max", "min") and len(outer.args) == 2:
        first, second = outer.args
        bound, held = (first, second) if isinstance(first, Number) else (second, first)
        if isinstance(bound, Number) and not isinstance(held, Number):
            kind = "a floor" if outer.name == "max" else "a cap"
            return f"{kind} of {bound.text}", held
    return None


def _cancelled(found: list[TermEdit]) -> list[TermEdit]:
    """Drop a term reported removed and added unchanged: it only moved
    between levels of the same product or sum."""
    out = list(found)
    for one in found:
        if one.kind != "removed" or one not in out:
            continue
        twin = next((other for other in out if other.kind == "added" and other.after == one.before), None)
        if twin is not None:
            out.remove(one)
            out.remove(twin)
    return out


def _keeps_sign(call: str, at: int) -> bool:
    """Whether a larger argument makes a larger result: `max`, `min`, `pow`'s base."""
    return call in ("max", "min", "floor", "round", "ceil") or (call == "pow" and at == 0)


def _calls(node: Node) -> frozenset[str]:
    return frozenset(one.describe() for one in fragment_nodes.references(node))


def _key(node: Node) -> str:
    return _canonical(_text(node))


def _text(node: Node) -> str:
    if isinstance(node, Choice):
        return f"if {node.condition} then {_text(node.then)} else {_text(node.otherwise)}"
    if isinstance(node, Binary) and node.operator not in fragment_nodes.PRECEDENCE:
        return f"{_text(node.left)} {node.operator} {_text(node.right)}"
    if isinstance(node, Call):
        return f"{node.name}({', '.join(_text(arg) for arg in node.args)})"
    if isinstance(node, Binary):
        rank = fragment_nodes.PRECEDENCE[node.operator]
        return f"{_ranked(node.left, rank)} {node.operator} {_ranked(node.right, rank + 1)}"
    if isinstance(node, Negated):
        return "-" + _ranked(node.inner, 3)
    return fragment_nodes.render(node)


def _ranked(node: Node, rank: int) -> str:
    text = _text(node)
    if isinstance(node, Choice) or (
        isinstance(node, Binary) and fragment_nodes.PRECEDENCE.get(node.operator, 0) < rank
    ):
        return f"({text})"
    return text


def _scaled(node: Node) -> tuple[bool, float, Node] | None:
    """`1 + c * X` or `c * X` (either way round) as (has the 1, c, X)."""
    one = False
    if isinstance(node, Binary) and node.operator == "+" and _is_number(node.left, 1.0):
        one, node = True, node.right
    if isinstance(node, Binary) and node.operator == "*":
        if isinstance(node.left, Number) and not isinstance(node.right, Number):
            return one, float(node.left.text), node.right
        if isinstance(node.right, Number) and not isinstance(node.left, Number):
            return one, float(node.right.text), node.left
    return None


def _is_number(node: Node, value: float) -> bool:
    return isinstance(node, Number) and float(node.text) == value


def _rule_name(ref: Reference) -> str:
    """The rule a call runs: `Breeding("PetArenaCrucBonus", ...)` is `Breeding.PetArenaCrucBonus`."""
    first = ref.args.split(",", 1)[0].strip()
    if first.startswith('"') and first.endswith('"') and len(first) > 1:
        return f"{ref.name}.{first.strip(chr(34))}"
    return f"{ref.name}.{ref.name}"


@cache
def _is_switch(rule: str) -> bool:
    """Whether a rule's whole body is `return if … then 1 else 0` (or 0 / 1)."""
    body = statements(rule)
    if len(body) != 1 or body[0].kind != "return":
        return False
    node = expression(body[0].expr)
    return (
        isinstance(node, Choice)
        and isinstance(node.then, Number)
        and isinstance(node.otherwise, Number)
        and {float(node.then.text), float(node.otherwise.text)} == {0.0, 1.0}
    )


def _stated(node: Node, factor: float | None) -> str:
    """The game's own text for the term, and whether the code matches it."""
    for one in fragment_nodes.references(node):
        resolved = one.annotation
        if resolved is None:
            continue
        # The annotation ends at its argument; the annotator keeps commas out.
        text = resolved[1].split(",")[0].strip()
        said = f'; the game\'s text: "{text}"'
        stated = _STATED_FACTOR.search(text)
        if stated is not None and factor is not None:
            matches = abs(float(stated.group(1)) - factor) < 1e-9
            said += ", which the code now matches" if matches else ", which the code does not match"
        return said
    return ""


@cache
def _declared_lower() -> frozenset[str]:
    """Rules declared to want a smaller result, beyond what their name says."""
    try:
        return frozenset(load("rule_directions").get("lower_is_better", []))
    except FileNotFoundError:
        return frozenset()


def _in(where: str) -> str:
    return f", in {where}" if where else ""


def _joined(where: str, more: str) -> str:
    return f"{where}, {more}" if where else more


def _listed(names: list[str]) -> str:
    return names[0] if len(names) == 1 else ", ".join(names[:-1]) + f" and {names[-1]}"


@dataclass(frozen=True)
class Context:
    """What a rule's reading needs from outside the rule itself."""

    #: The new version's rules, by `Function.rule` name, for switch detection.
    rules: Mapping[str, str] = field(default_factory=dict)
    #: Rules new in this patch, whose bodies are read beside a call to them.
    fresh: frozenset[str] = frozenset()
    #: The rule being read, whose name says which way is better.
    rule: str = ""


class _Rewrite(Exception):
    """The change is a rewrite rather than an edit, so the rule is shown whole."""
