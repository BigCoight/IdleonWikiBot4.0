"""The Idle Skilling Crossover rewards: what each tier drops.

One branch, ``"GiveIdleSkillingReward"==e`` (``ActorEvents_345`` in 1.22). It
works out which tier a player has earned and runs a chain of tests on it,
``0==U``, ``1==U``, …, each tier dropping items the code names::

    if (0 == U) for (var Y = 0; 10 > Y;) DropSomething("PremiumGem", 30, …)
    else if (1 == U) { DropSomething("CardPack3", 1, …); DropSomething("CardPack3", 1, …) }
    else if (2 == U) DropSomething("EquipmentHats76", 1, …), OptionsListAccount[121] = 2
    …

**A tier is a test of one variable against a whole number**, the last test
of a condition the minifier folded statements into (``if (…, 0 == U)``); the
variable tested most is the tier. Each drop is kept with its quantity and the
count of the loops around it inside the tier, and each account slot the tier
raises (the arcade's balls, ``OptionsListAccount[74] += 750``) or sets to a
number is kept with it. How a player earns a tier is the code's arithmetic on
the player's name and is not read.
"""

from __future__ import annotations

from collections import Counter
from typing import Any

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import (
    account_slot,
    behaviour_prototypes,
    literal,
    matches,
    place_of,
    raised_by,
    text_of,
    unwrapped,
)
from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.models.base import Model

#: The branch key.
KEY = "GiveIdleSkillingReward"

#: The call that drops an item.
DROP = "_customBlock_DropSomething"


def read_crossover_rewards(root: Node, source: bytes) -> Record:
    """Each tier's drops and the account slots it sets.

    Raises:
        FactNotFound: If the branch is not there once, or holds no tier chain.
    """
    branches = [
        one["if"]
        for one in matches(
            root,
            "((if_statement condition: (parenthesized_expression (binary_expression"
            " left: (string (string_fragment) @key)))) @if"
            ' (#eq? @key "' + KEY + '"))',
        )
    ]
    if len(branches) != 1:
        raise FactNotFound(f"{len(branches)} branches test {KEY}, not one")
    branch = branches[0].child_by_field_name("consequence")
    assert branch is not None
    tests = [
        test
        for test in (_tier_test(one["if"], source) for one in matches(branch, "((if_statement) @if)"))
        if test is not None
    ]
    if not tests:
        raise FactNotFound(f"the {KEY} branch tests no tier")
    tier, _ = Counter(name for _, name, _ in tests).most_common(1)[0]
    tiers: list[dict[str, Any]] = []
    for node, name, number in tests:
        if name != tier:
            continue
        consequence = node.child_by_field_name("consequence")
        assert consequence is not None
        tiers.append(
            {
                "tier": number,
                "drops": _drops(consequence, source),
                "raises": _raises(consequence, source),
                "sets": {str(slot): value for slot, value in _sets(consequence, source)},
            }
        )
    return {
        "place": place_of(behaviour_prototypes(root, source), branches[0], source),
        "tiers": sorted(tiers, key=lambda one: one["tier"]),
    }


def _tier_test(statement: Node, source: bytes) -> tuple[Node, str, Any] | None:
    """``(statement, U, n)`` where the statement's test is ``n == U``."""
    condition = statement.child_by_field_name("condition")
    if condition is None:
        return None
    test = unwrapped(condition)
    while test.type == "sequence_expression" and test.named_children:
        test = unwrapped(test.named_children[-1])
    if test.type != "binary_expression":
        return None
    operator = test.child_by_field_name("operator")
    left, right = test.child_by_field_name("left"), test.child_by_field_name("right")
    if operator is None or left is None or right is None or text_of(operator, source) != "==":
        return None
    if left.type != "number" or right.type != "identifier":
        return None
    return statement, text_of(right, source), literal(left, source)


def _raises(node: Node, source: bytes) -> dict[str, float]:
    """The account slots ``node`` raises by a literal, by slot."""
    found: dict[str, float] = {}
    for one in matches(node, "((assignment_expression) @set)"):
        left, right = one["set"].child_by_field_name("left"), one["set"].child_by_field_name("right")
        slot = account_slot(left, source) if left is not None else None
        added = raised_by(right, slot, source) if slot is not None and right is not None else None
        if slot is not None and added is not None:
            found[str(slot)] = found.get(str(slot), 0) + added
    return found


def _drops(consequence: Node, source: bytes) -> list[dict[str, Any]]:
    found: list[dict[str, Any]] = []
    for one in matches(
        consequence,
        "((call_expression function: (member_expression property: (property_identifier) @f)"
        ' arguments: (arguments . (string) @item . (_) @quantity)) @call (#eq? @f "' + DROP + '"))',
    ):
        quantity = unwrapped(one["quantity"])
        found.append(
            {
                "item": literal(one["item"], source),
                "quantity": literal(quantity, source) if quantity.type == "number" else text_of(quantity, source),
                "times": _times(one["call"], consequence, source),
            }
        )
    return found


def _times(node: Node, top: Node, source: bytes) -> int | str:
    """The product of the literal counts of the loops around ``node`` inside ``top``."""
    times: int | str = 1
    current = node.parent
    while current is not None and current != top.parent:
        if current.type == "for_statement":
            condition = current.child_by_field_name("condition")
            count = _count(condition, source) if condition is not None else None
            times = times * count if isinstance(times, int) and isinstance(count, int) else text_of(current, source)[:80]
        current = current.parent
    return times


def _count(condition: Node, source: bytes) -> int | None:
    """``N`` where ``condition`` is ``N > i``."""
    if condition.type == "expression_statement" and condition.named_children:
        condition = condition.named_children[0]
    test = unwrapped(condition)
    if test.type != "binary_expression":
        return None
    operator = test.child_by_field_name("operator")
    left = test.child_by_field_name("left")
    if operator is None or left is None or text_of(operator, source) != ">" or left.type != "number":
        return None
    value = literal(left, source)
    return value if isinstance(value, int) else None


def _sets(node: Node, source: bytes) -> list[tuple[int, Any]]:
    found: list[tuple[int, Any]] = []
    for one in matches(node, "((assignment_expression right: (number) @value) @set)"):
        left = one["set"].child_by_field_name("left")
        slot = account_slot(left, source) if left is not None else None
        if slot is not None:
            found.append((slot, literal(one["value"], source)))
    return found


class Drop(Model):
    """One drop: the item, its quantity and how many times it drops, each kept
    as the code's text where the code computes it."""

    item: str
    quantity: int | float | str
    times: int | str


class Tier(Model):
    """One of ``CrossoverRewardsRecord.tiers``."""

    tier: int
    drops: list[Drop]
    raises: dict[str, float]
    sets: dict[str, int]


class CrossoverRewardsRecord(Model):
    """The ``crossover_rewards`` record."""

    place: str
    tiers: list[Tier]


CROSSOVER_REWARDS = Fact(
    name="crossover_rewards",
    at=WHOLE_FILE,
    about="the Idle Skilling Crossover rewards: each tier's drops",
    read=read_crossover_rewards,
    gives=CrossoverRewardsRecord,
)
