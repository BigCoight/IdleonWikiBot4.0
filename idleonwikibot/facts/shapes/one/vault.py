"""The vault rules shape: how an upgrade vault's bonus and cost branches scale
each upgrade, read from the two dispatch branches.

The bonus branch, past its tutorial test, is a choice by position: the first
test lists the plain positions (999 is the code's filler, not a position); each
later ``N == t`` names a special upgrade -- the mastery it multiplies by, each
``c * max(0, level - n)`` extra and an ``(1 + floor(level / n) / d)`` factor --
and each ``K > t`` a range below ``K`` multiplied by a mastery. The cost branch
grows by ``pow(g, max(0, t - n))``.
"""

from __future__ import annotations

from dataclasses import dataclass

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import literal, matches, text_of, unwrapped
from idleonwikibot.core.extract.facts import FactNotFound, Record
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.facts.shapes.values import entries, number


@dataclass(frozen=True, eq=False)
class VaultRules:
    """``{"plain", "special", "ranges", "cost_growth", "cost_growth_after"}``
    from the branches ``bonus`` and ``cost``. Compared and hashed as itself.

    Raises:
        FactNotFound: If a branch is missing, its first test is not a list of
            positions, a later test is not ``N==t`` or ``K>t``, or the cost
            growth is not ``pow(g, max(0, t - n))``.
    """

    bonus: str
    cost: str

    def __call__(self, node: Node, source: bytes) -> Record:
        return _read(node, source, self.bonus, self.cost)


def _read(root: Node, source: bytes, bonus: str, cost: str) -> Record:
    chain = _branch(root, source, bonus)
    # The first test excludes the tutorial; its consequence holds the rule.
    if chain.type != "ternary_expression":
        raise FactNotFound(f"{bonus} returns no choice")
    rule = unwrapped(_part(chain, "consequence"))
    if rule.type != "ternary_expression":
        raise FactNotFound(f"{bonus}: the rule is not a choice by position")
    plain = sorted({at for at in _equal_positions(_part(rule, "condition"), source) if at != 999})
    if not plain:
        raise FactNotFound(f"{bonus}: the first test names no positions")
    special: dict[str, Json] = {}
    ranges: list[Json] = []
    node = unwrapped(_part(rule, "alternative"))
    while node.type == "ternary_expression":
        test = unwrapped(_part(node, "condition"))
        branch = _part(node, "consequence")
        mastery = _mastery(branch, source, bonus)
        operator = text_of(_part(test, "operator"), source) if test.type == "binary_expression" else ""
        left, right = (unwrapped(_part(test, side)) for side in ("left", "right")) if operator else (test, test)
        if operator == "==" and left.type == "number":
            special[str(literal(left, source))] = {
                "mastery": mastery,
                "extra": _extra(branch, source),
                "every": _every(branch, source),
            }
        elif operator == ">" and left.type == "number" and mastery is not None:
            ranges.append([int(literal(left, source)), mastery])
        else:
            raise FactNotFound(f"{bonus}: a test is not N==t or K>t: {text_of(test, source)[:60]}")
        node = unwrapped(_part(node, "alternative"))
    growth, after = _growth(_branch(root, source, cost), source, cost)
    return {"plain": [*plain], "special": special, "ranges": ranges, "cost_growth": growth, "cost_growth_after": after}


def _branch(root: Node, source: bytes, name: str) -> Node:
    """The expression ``if("<name>"==e)return <expression>`` returns."""
    for found in matches(
        root,
        "((if_statement condition: (parenthesized_expression (binary_expression left: (string (string_fragment) @s)))"
        f' consequence: (return_statement (_) @value)) (#eq? @s "{name}"))',
    ):
        return unwrapped(found["value"])
    raise FactNotFound(f"no {name} branch returns a value")


def _part(node: Node, field: str) -> Node:
    child = node.child_by_field_name(field)
    if child is None:
        raise FactNotFound(f"a {node.type} with no {field}")
    return child


def _equal_positions(test: Node, source: bytes) -> list[int]:
    """Every ``N`` of the ``N==t`` tests joined by ``||`` in ``test``."""
    found = []
    for one in matches(test, "((binary_expression left: (number) @n operator: \"==\" right: (identifier)))"):
        value = literal(one["n"], source)
        if isinstance(value, int):
            found.append(value)
    return found


def _mastery(branch: Node, source: bytes, bonus: str) -> int | None:
    """``M`` of the ``VaultUpgBonus(M)`` a branch multiplies by."""
    for call in matches(
        branch,
        "((call_expression arguments: (arguments (string (string_fragment) @s) (number) @m (_)))"
        f' (#eq? @s "{bonus}"))',
    ):
        value = literal(call["m"], source)
        if isinstance(value, int):
            return value
    return None


def _extra(branch: Node, source: bytes) -> list[Json]:
    """``[c, n]`` for each ``c*Math.max(0, level - n)`` (``c`` 1 where absent)."""
    out: list[Json] = []
    for call in matches(
        branch,
        "((call_expression function: (member_expression property: (property_identifier) @f)"
        ' arguments: (arguments (number) @zero (binary_expression right: (number) @n) @d)) @call (#eq? @f "max"))',
    ):
        if literal(call["zero"], source) != 0 or text_of(_part(call["d"], "operator"), source) != "-":
            continue
        parent = call["call"].parent
        times = 1.0
        if parent is not None and parent.type == "binary_expression" and text_of(_part(parent, "operator"), source) == "*":
            left = unwrapped(_part(parent, "left"))
            if left.type == "number":
                times = float(literal(left, source))
        out.append([times, float(literal(call["n"], source))])
    return sorted(out, key=lambda pair: number(entries(pair)[1]))


def _every(branch: Node, source: bytes) -> list[Json] | None:
    """``[n, d]`` of a ``(1 + Math.floor(level / n) / d)`` factor, or None."""
    for call in matches(
        branch,
        "((binary_expression left: (call_expression function: (member_expression property: (property_identifier) @f)"
        " arguments: (arguments (binary_expression right: (number) @n))) right: (number) @d) @b"
        ' (#eq? @f "floor"))',
    ):
        if text_of(_part(call["b"], "operator"), source) == "/":
            return [float(literal(call["n"], source)), float(literal(call["d"], source))]
    return None


def _growth(node: Node, source: bytes, cost: str) -> tuple[float, int]:
    """``(g, n)`` of the cost branch's ``Math.pow(g, Math.max(0, t - n))``."""
    for call in matches(
        node,
        "((call_expression function: (member_expression property: (property_identifier) @f)"
        " arguments: (arguments (number) @g (call_expression arguments: (arguments (number) @zero"
        ' (binary_expression right: (number) @n))))) (#eq? @f "pow"))',
    ):
        if literal(call["zero"], source) == 0:
            after = literal(call["n"], source)
            if isinstance(after, int):
                return float(literal(call["g"], source)), after
    raise FactNotFound(f"{cost}: no Math.pow(g, Math.max(0, t - n))")
