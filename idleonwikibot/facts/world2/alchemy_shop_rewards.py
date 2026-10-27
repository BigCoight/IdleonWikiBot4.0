"""What each Liquid Shop purchase gives, from the game's purchase event.

The shop's rows (``AlchemyDescription[5]``) hold each purchase's name, text and
cost, not what it gives. That is the ``_customEvent_AlchShopPurchase`` method,
one branch per purchase on its index::

    "0"==this._TRIGGERtext ? (this._DummyNumber3=c.randomFloat(),
        this._DTreward = .18>R ? "ObolBronze0" : ... : .83>R||.91>R ? "ObolBronzeChoppin" : ... : "ObolBronzeDamage", ...)
    : "2"==this._TRIGGERtext ? (this._DTreward=""+k._customBlock_GiveItem("PureWater",1), ...)
    : ...

A random purchase is a threshold chain on one roll: each step gives what is
below its threshold (the largest of a step's ``||`` thresholds), and
``"ObolGold"+c.randomInt(0,3)`` is one of ObolGold0 to ObolGold3 alike. A fixed
purchase names its item and quantity; a quantity the code computes is None. A
purchase that gives no item (a bonus it raises) has no entry.
"""

from __future__ import annotations

from typing import Any

from tree_sitter import Node

from idleonwikibot.core.extract import nodes
from idleonwikibot.core.extract.code_literals import literal, matches, text_of, unwrapped
from idleonwikibot.core.extract.evaluate_values import parse_number
from idleonwikibot.core.extract.facts import (
    WHOLE_FILE,
    Fact,
    FactNotFound,
    Record,
    exactly_one,
    walk,
)
from idleonwikibot.models._core.base import Model

METHOD = "_customEvent_AlchShopPurchase"
SELECTOR = "this._TRIGGERtext"
REWARD = "this._DTreward"
GIVE = "k._customBlock_GiveItem"


def _threshold(condition: Node, source: bytes) -> tuple[float, str]:
    """The number and the expression of ``number > R``, the largest of an ``||``."""
    condition = unwrapped(condition)
    operator = text_of(nodes.field(condition, "operator"), source) if condition.type == "binary_expression" else ""
    if operator == "||":
        left = _threshold(nodes.field(condition, "left"), source)
        right = _threshold(nodes.field(condition, "right"), source)
        if left[1] != right[1]:
            raise FactNotFound(f"`{text_of(condition, source)[:80]}` compares two rolls")
        return max(left[0], right[0]), left[1]
    lower, subject = nodes.field(condition, "left"), nodes.field(condition, "right")
    if operator == ">" and unwrapped(lower).type == "number":
        return float(parse_number(text_of(unwrapped(lower), source))), text_of(subject, source)
    raise FactNotFound(f"`{text_of(condition, source)[:80]}` is not `number > roll`")


def _items(node: Node, source: bytes) -> list[str]:
    """A literal item, or ``"Prefix"+c.randomInt(a,b)`` as each of its items."""
    node = unwrapped(node)
    if node.type == "binary_expression" and text_of(nodes.field(node, "operator"), source) == "+":
        prefix = literal(nodes.field(node, "left"), source)
        pick = unwrapped(nodes.field(node, "right"))
        callee = text_of(nodes.field(pick, "function"), source) if pick.type == "call_expression" else ""
        if not isinstance(prefix, str) or callee != "c.randomInt":
            raise FactNotFound(f"`{text_of(node, source)[:80]}` is not a prefix and a random number")
        low, high = (literal(one, source) for one in nodes.field(pick, "arguments").named_children)
        return [f"{prefix}{number}" for number in range(int(low), int(high) + 1)]
    value = literal(node, source)
    if not isinstance(value, str):
        raise FactNotFound(f"`{text_of(node, source)[:80]}` is not an item")
    return [value]


def _chain(node: Node, source: bytes) -> list[dict[str, Any]]:
    steps: list[dict[str, Any]] = []
    reads: str | None = None
    node = unwrapped(node)
    while node.type == "ternary_expression":
        below, subject = _threshold(nodes.field(node, "condition"), source)
        if reads not in (None, subject):
            raise FactNotFound(f"a step compares `{subject}`, not `{reads}`")
        reads = subject
        steps.append({"below": below, "items": _items(nodes.field(node, "consequence"), source)})
        node = unwrapped(nodes.field(node, "alternative"))
    steps.append({"below": None, "items": _items(node, source)})
    return steps


def _given(branch: Node, source: bytes) -> dict[str, Any] | None:
    """What one purchase's branch gives: a chain, or an item and quantity."""
    for node in walk(branch):
        if node.type != "assignment_expression" or text_of(nodes.field(node, "left"), source) != REWARD:
            continue
        value = unwrapped(nodes.field(node, "right"))
        if value.type == "ternary_expression":
            return {"steps": _chain(value, source)}
        for call in walk(value):
            if call.type == "call_expression" and text_of(nodes.field(call, "function"), source) == GIVE:
                item, quantity = nodes.field(call, "arguments").named_children[:2]
                try:
                    count: float | None = float(literal(quantity, source))
                except FactNotFound:
                    count = None
                return {"item": literal(item, source), "quantity": count}
        raise FactNotFound(f"`{text_of(value, source)[:80]}` is neither a chain nor a gift")
    return None


def read_shop_rewards(root: Node, source: bytes) -> Record:
    """Each purchase's reward, by the purchase's index.

    Raises:
        FactNotFound: If the method is missing, or a reward is not one of the
            shapes above.
    """
    found = matches(
        root,
        f'(pair key: (property_identifier) @k value: (function_expression) @f (#eq? @k "{METHOD}"))',
    )
    exactly_one(found, f"the definition of {METHOD}")
    rewards: dict[str, Any] = {}
    for node in walk(found[0]["f"]):
        # A branch is `"k"==SELECTOR ? (...) : ...`, the last one `"k"==SELECTOR && (...)`.
        if node.type == "ternary_expression":
            condition, body = unwrapped(nodes.field(node, "condition")), nodes.field(node, "consequence")
        elif node.type == "binary_expression" and text_of(nodes.field(node, "operator"), source) == "&&":
            condition, body = unwrapped(nodes.field(node, "left")), nodes.field(node, "right")
        else:
            continue
        if condition.type != "binary_expression" or text_of(nodes.field(condition, "right"), source) != SELECTOR \
                or text_of(nodes.field(condition, "operator"), source) != "==":
            continue
        index = literal(nodes.field(condition, "left"), source)
        given = _given(body, source)
        if given is not None:
            rewards[str(index)] = given
    if not rewards:
        raise FactNotFound(f"{METHOD} has no purchase branches")
    return {"purchases": rewards}


class Step(Model):
    """One of ``Purchase.steps``."""

    below: float | None
    items: list[str]


class Purchase(Model):
    """One value of ``AlchemyShopRewardsRecord.purchases``, by its key."""

    steps: list[Step] | None = None
    item: str | None = None
    quantity: float | None = None


class AlchemyShopRewardsRecord(Model):
    """The ``alchemy_shop_rewards`` record."""

    purchases: dict[str, Purchase]


ALCHEMY_SHOP_REWARDS = Fact(
    name="alchemy_shop_rewards",
    at=WHOLE_FILE,
    about="what each Liquid Shop purchase gives, and the odds of a random one",
    read=read_shop_rewards,
    gives=AlchemyShopRewardsRecord,
)
