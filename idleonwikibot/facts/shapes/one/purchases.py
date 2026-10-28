"""The purchases shape: what each purchase of a shop hands out, read from the
method that runs a purchase.

The method branches on a trigger (``"k" == selector ? (...) : ...``, the last
``"k" == selector && (...)``); a branch that assigns the reward field gives
either a chain of draws -- ``number > roll ? item : ...``, an item written
``"Prefix" + randomInt(a, b)`` being each of its items -- or one item and
quantity through the gift call.
"""

from __future__ import annotations

from dataclasses import dataclass

from tree_sitter import Node

from idleonwikibot.core.extract import nodes
from idleonwikibot.core.extract.code_literals import literal, matches, text_of, unwrapped
from idleonwikibot.core.extract.evaluate_values import parse_number
from idleonwikibot.core.extract.facts import FactNotFound, Record, exactly_one, walk
from idleonwikibot.core.extract.game_values import Json


@dataclass(frozen=True, eq=False)
class Purchases:
    """``{"purchases": {index: {"steps"} | {"item", "quantity"}}}``. Compared
    and hashed as itself.

    Raises:
        FactNotFound: If the method is missing, or a reward is neither shape.
    """

    method: str
    selector: str
    reward: str
    give: str

    def __call__(self, node: Node, source: bytes) -> Record:
        return _read(node, source, self)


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


def _chain(node: Node, source: bytes) -> list[dict[str, Json]]:
    steps: list[dict[str, Json]] = []
    reads: str | None = None
    node = unwrapped(node)
    while node.type == "ternary_expression":
        below, subject = _threshold(nodes.field(node, "condition"), source)
        if reads not in (None, subject):
            raise FactNotFound(f"a step compares `{subject}`, not `{reads}`")
        reads = subject
        steps.append({"below": below, "items": [*_items(nodes.field(node, "consequence"), source)]})
        node = unwrapped(nodes.field(node, "alternative"))
    steps.append({"below": None, "items": [*_items(node, source)]})
    return steps


def _given(branch: Node, source: bytes, reward: str, give: str) -> dict[str, Json] | None:
    """What one purchase's branch gives: a chain, or an item and quantity."""
    for node in walk(branch):
        if node.type != "assignment_expression" or text_of(nodes.field(node, "left"), source) != reward:
            continue
        value = unwrapped(nodes.field(node, "right"))
        if value.type == "ternary_expression":
            return {"steps": [*_chain(value, source)]}
        for call in walk(value):
            if call.type == "call_expression" and text_of(nodes.field(call, "function"), source) == give:
                item, quantity = nodes.field(call, "arguments").named_children[:2]
                try:
                    count: float | None = float(literal(quantity, source))
                except FactNotFound:
                    count = None
                return {"item": literal(item, source), "quantity": count}
        raise FactNotFound(f"`{text_of(value, source)[:80]}` is neither a chain nor a gift")
    return None


def _read(root: Node, source: bytes, shape: Purchases) -> Record:
    method, selector = shape.method, shape.selector
    found = matches(
        root,
        f'(pair key: (property_identifier) @k value: (function_expression) @f (#eq? @k "{method}"))',
    )
    exactly_one(found, f"the definition of {method}")
    rewards: dict[str, Json] = {}
    for node in walk(found[0]["f"]):
        # A branch is `"k"==selector ? (...) : ...`, the last one `"k"==selector && (...)`.
        if node.type == "ternary_expression":
            condition, body = unwrapped(nodes.field(node, "condition")), nodes.field(node, "consequence")
        elif node.type == "binary_expression" and text_of(nodes.field(node, "operator"), source) == "&&":
            condition, body = unwrapped(nodes.field(node, "left")), nodes.field(node, "right")
        else:
            continue
        if condition.type != "binary_expression" or text_of(nodes.field(condition, "right"), source) != selector \
                or text_of(nodes.field(condition, "operator"), source) != "==":
            continue
        index = literal(nodes.field(condition, "left"), source)
        given = _given(body, source, shape.reward, shape.give)
        if given is not None:
            rewards[str(index)] = given
    if not rewards:
        raise FactNotFound(f"{method} has no purchase branches")
    return {"purchases": rewards}
