"""The first wave each monument reward can be offered at, from the reward rolls.

When a monument's wave ends, each of its three choices is a reward rolled as
``randomInt(0, 0 | Math.min(9, ...))``: an expression of the run's counter
(``_GenINFO[n]``, 0 on the first wave) and of ``c.randomFloat()``. The
choices are stored in ``_GenINFO[slot]``, and the screen drawing them reads
reward ``HolesInfo[32][choice + 10 * monument]``, which ties a slot to its
monument::

    Bravery: Math.min(9, 2 + (Math.min(1, w / 2) + (Math.min(3, w / 4)
             + Math.min(3, Math.floor(Math.pow(c.randomFloat(), 2) * w / 15)))))

A reward ``k`` can be offered from the first counter value at which the
expression, with ``c.randomFloat()`` at its largest (just below 1), is at
least ``k``; its wave is that counter plus 1. The record:
``{"<monument>": [first wave of reward 0, ..., of reward 9]}``.

The rolls and the screen's reads are found on the syntax tree; a roll is run on
its canonical tree with the counter bound and the draw at its largest.
"""

from __future__ import annotations

import math
from collections.abc import Callable
from dataclasses import dataclass

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import literal, matches, text_of, unwrapped
from idleonwikibot.core.extract.facts import FactNotFound, Record
from idleonwikibot.core.logic.canonical import Canon, text
from idleonwikibot.facts.shapes.anchors import canonical_of
from idleonwikibot.facts.shapes.composite import Within
from idleonwikibot.facts.shapes.holes import HoleRefused, Int


@dataclass(frozen=True, eq=False)
class MonumentWaves:
    """``{monument: [first wave of each reward]}``, the monument by its place in ``HolesInfo[41]``.

    Raises:
        FactNotFound: If a roll or its screen is not in the shape above.

    Compared and hashed as itself.
    """

    def __call__(self, node: Node, source: bytes) -> Record:
        return _read(node, source)


#: How many waves are searched for a reward's first; a search limit, not the game's.
LAST_WAVE = 1000
#: ``c.randomFloat()`` at its largest: ``floor(r ** 2 * x)`` reaches ``ceil(x) - 1``.
LARGEST_RANDOM = 1 - 1e-12
CALLS: dict[str, Callable[..., float]] = {"min": min, "max": max, "floor": math.floor, "pow": pow}

#: ``this.<name> = <value>``.
SET = (
    "((assignment_expression left: (member_expression object: (this) property: (property_identifier) @p)"
    ' right: (_) @value) @set (#eq? @p "{}"))'
)
#: Where the screen reads a choice's reward.
REWARD = Within("CustomLists.h.HolesInfo[32][this._DN2 + $offset]", {"offset": Int()})


def _value(node: Canon, w: float) -> float:
    """A roll's value at counter ``w``: numbers, ``+ - * /``, the four calls above,
    a scratch-list read (the counter) and the draw.

    Raises:
        FactNotFound: If the roll holds anything else.
    """
    if node.kind == "num" and isinstance(node.value, float):
        return node.value
    if node.kind == "binary" and node.label in {"+", "-", "*", "/"}:
        values = [_value(one, w) for one in node.children]
        if node.label == "+":
            return sum(values)
        if node.label == "*":
            return math.prod(values)
        first, second = values
        return first - second if node.label == "-" else first / second
    if node.kind == "call" and node.label in CALLS:
        return float(CALLS[node.label](*(_value(one, w) for one in node.children)))
    said = text(node)
    if said == "random.randomFloat()":
        return LARGEST_RANDOM
    if said.startswith("this._GenINFO[") and said.endswith("]") and said[len("this._GenINFO["):-1].isdigit():
        return w
    raise FactNotFound(f"a monument reward roll holds `{said[:60]}`, not a known shape")


def _rewards(roll: Canon) -> int:
    """How many rewards a roll picks among: the ``n`` of its ``min(n, ...)``, plus one.

    Raises:
        FactNotFound: If the roll is not capped by a number.
    """
    caps = [one.value for one in roll.children if one.kind == "num" and isinstance(one.value, float)] if roll.kind == "call" and roll.label == "min" else []
    if len(caps) != 1 or not caps[0].is_integer():
        raise FactNotFound(f"a monument reward roll is not capped by a number: `{text(roll)[:60]}`")
    return int(caps[0]) + 1


def _waves(roll: Canon) -> list[int]:
    highest = [math.floor(_value(roll, w)) for w in range(LAST_WAVE)]
    out = []
    for reward in range(_rewards(roll)):
        first = next((w for w, top in enumerate(highest) if top >= reward), None)
        if first is None:
            raise FactNotFound(f"monument reward {reward} is offered at no wave below {LAST_WAVE}")
        out.append(first + 1)
    return out


def _following(node: Node) -> Node | None:
    """The comma element, or the statement, after the one ``node`` is: out of
    a sequence it ends, to what follows the sequence."""
    item = node
    while item.next_named_sibling is None and item.parent is not None and item.parent.type in {
        "parenthesized_expression", "expression_statement", "sequence_expression", "for_statement",
    }:
        item = item.parent
    return item.next_named_sibling


def _rolls(root: Node, source: bytes) -> dict[str, Canon]:
    """Each roll ``this._DN1 = randomInt(0, 0 | <roll>)`` stored next in ``_GenINFO[slot]``, by slot."""
    rolls: dict[str, Canon] = {}
    for one in matches(root, SET.format("_DN1")):
        value = unwrapped(one["value"])
        called = value.child_by_field_name("function") if value.type == "call_expression" else None
        arguments = value.child_by_field_name("arguments") if called is not None else None
        if called is None or arguments is None or not text_of(called, source).endswith(".randomInt"):
            continue
        bounds = arguments.named_children
        if len(bounds) != 2 or text_of(bounds[0], source) != "0":
            continue
        top = unwrapped(bounds[1])
        floored, right = top.child_by_field_name("left"), top.child_by_field_name("right")
        if top.type == "binary_expression" and floored is not None and right is not None and text_of(floored, source) == "0":
            top = unwrapped(right)
        stored = _following(one["set"])
        target = stored.named_children[0] if stored is not None and stored.type == "expression_statement" else stored
        while target is not None and target.type == "sequence_expression" and target.named_children:
            target = target.named_children[0]
        if target is None or target.type != "assignment_expression":
            continue
        left, right = target.child_by_field_name("left"), target.child_by_field_name("right")
        slot = left.child_by_field_name("object") if left is not None and left.type == "subscript_expression" else None
        index = slot.child_by_field_name("index") if slot is not None and slot.type == "subscript_expression" else None
        if right is None or text_of(right, source) != "this._DN1" or index is None or index.type != "number":
            continue
        rolls.setdefault(str(literal(index, source)), canonical_of(top))
    return rolls


def _monuments(root: Node, source: bytes) -> dict[str, int]:
    """Each slot the screen reads a choice from, by the monument its reward belongs to."""
    monuments: dict[str, int] = {}
    for one in matches(root, SET.format("_DN2")):
        value = canonical_of(unwrapped(one["value"]))
        said = text(value)
        if not (said.startswith("this._GenINFO[") and said.count("[") == 2):
            continue
        slot = said[len("this._GenINFO["):said.index("]")]
        drawn = _following(one["set"])
        if drawn is None or not slot.isdigit():
            continue
        shown = canonical_of(drawn)
        if "HolesInfo[32]" not in text(shown):
            continue
        try:
            offset = REWARD.read(shown)["offset"]
        except HoleRefused:
            offset = 0
        monuments.setdefault(slot, offset // 10)
    return monuments


def _read(root: Node, source: bytes) -> Record:
    rolls, monuments = _rolls(root, source), _monuments(root, source)
    found = {str(monuments[slot]): _waves(rolls[slot]) for slot in rolls if slot in monuments}
    if not found or len(found) != len(rolls):
        raise FactNotFound(f"the monument reward rolls: {len(rolls)} rolls, {len(found)} tied to a monument")
    return dict(sorted(found.items()))
