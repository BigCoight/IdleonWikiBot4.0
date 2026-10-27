"""How the Upgrade Vault's bonuses and costs grow, as ``_customBlock_Summoning`` computes them.

The ``VaultUpgBonus`` branch gives most upgrades ``level * value``; the rest are
multiplied by a Vault Mastery upgrade, chosen by the upgrade's position::

    32==t||1==t||6==t||... ? LV*UpgradeVault[t][5]
    : 0==t ? (LV*UpgradeVault[t][5] + (max(0,LV-25) + (max(0,LV-50) + max(0,LV-100)))) * (1+VaultUpgBonus(32)/100)
    : 60==t ? (... + 2*max(0,LV-100) + ...) * (1+floor(LV/25)/5) * (1+VaultUpgBonus(61)/100)
    : 32>t ? LV*UpgradeVault[t][5] * (1+VaultUpgBonus(32)/100)
    : 61>t ? ... VaultUpgBonus(61) : 89>t ? ... VaultUpgBonus(89) : 0

and the ``VaultUpgCost`` branch raises the cost of the later upgrades by a
growth per position past a point: ``Math.pow(1.1, Math.max(0, t - 61))``.
"""

from __future__ import annotations

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import literal, matches, text_of, unwrapped
from idleonwikibot.core.extract.facts import Block, Fact, FactNotFound, Record
from idleonwikibot.models._core.base import Model

BONUS, COST = "VaultUpgBonus", "VaultUpgCost"


def read_vault_rules(root: Node, source: bytes) -> Record:
    """``{"plain", "special", "ranges", "cost_growth", "cost_growth_after"}``.

    Raises:
        FactNotFound: If a branch is missing, its first test is not a list of
            positions, a later test is not ``N==t`` or ``K>t``, or the cost
            growth is not ``Math.pow(g, Math.max(0, t - n))``.
    """
    chain = _branch(root, source, BONUS)
    # The first test excludes the tutorial; its consequence holds the rule.
    if chain.type != "ternary_expression":
        raise FactNotFound(f"{BONUS} returns no choice")
    rule = unwrapped(_part(chain, "consequence"))
    if rule.type != "ternary_expression":
        raise FactNotFound(f"{BONUS}: the rule is not a choice by position")
    plain = sorted({at for at in _equal_positions(_part(rule, "condition"), source) if at != 999})
    if not plain:
        raise FactNotFound(f"{BONUS}: the first test names no positions")
    special: dict[str, dict[str, object]] = {}
    ranges: list[list[int]] = []
    node = unwrapped(_part(rule, "alternative"))
    while node.type == "ternary_expression":
        test = unwrapped(_part(node, "condition"))
        branch = _part(node, "consequence")
        mastery = _mastery(branch, source)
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
            raise FactNotFound(f"{BONUS}: a test is not N==t or K>t: {text_of(test, source)[:60]}")
        node = unwrapped(_part(node, "alternative"))
    growth, after = _growth(_branch(root, source, COST), source)
    return {"plain": plain, "special": special, "ranges": ranges, "cost_growth": growth, "cost_growth_after": after}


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


def _mastery(branch: Node, source: bytes) -> int | None:
    """``M`` of the ``VaultUpgBonus(M)`` a branch multiplies by."""
    for call in matches(
        branch,
        "((call_expression arguments: (arguments (string (string_fragment) @s) (number) @m (_)))"
        f' (#eq? @s "{BONUS}"))',
    ):
        value = literal(call["m"], source)
        if isinstance(value, int):
            return value
    return None


def _extra(branch: Node, source: bytes) -> list[list[float]]:
    """``[c, n]`` for each ``c*Math.max(0, level - n)`` (``c`` 1 where absent)."""
    out = []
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
    return sorted(out, key=lambda pair: pair[1])


def _every(branch: Node, source: bytes) -> list[float] | None:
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


def _growth(cost: Node, source: bytes) -> tuple[float, int]:
    """``(g, n)`` of the cost branch's ``Math.pow(g, Math.max(0, t - n))``."""
    for call in matches(
        cost,
        "((call_expression function: (member_expression property: (property_identifier) @f)"
        " arguments: (arguments (number) @g (call_expression arguments: (arguments (number) @zero"
        ' (binary_expression right: (number) @n))))) (#eq? @f "pow"))',
    ):
        if literal(call["zero"], source) == 0:
            after = literal(call["n"], source)
            if isinstance(after, int):
                return float(literal(call["g"], source)), after
    raise FactNotFound(f"{COST}: no Math.pow(g, Math.max(0, t - n))")


class Special(Model):
    """One value of ``UpgradeVaultRulesRecord.special``, by its key."""

    mastery: int
    extra: list[list[float]]
    every: list[float] | None


class UpgradeVaultRulesRecord(Model):
    """The ``upgrade_vault_rules`` record."""

    plain: list[int]
    special: dict[str, Special]
    ranges: list[list[int]]
    cost_growth: float
    cost_growth_after: int


UPGRADE_VAULT_RULES = Fact(
    name="upgrade_vault_rules",
    at=Block("Summoning"),
    about="which Vault Mastery boosts each Upgrade Vault upgrade, the extra tiers, and the cost growth",
    read=read_vault_rules,
    gives=UpgradeVaultRulesRecord,
)
