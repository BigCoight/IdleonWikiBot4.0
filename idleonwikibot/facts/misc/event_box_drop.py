"""The event box monsters drop: its gates, its roll, the daily cap, and the tokens beside it.

One site, the kill handler (``ActorEvents_1._event_KILL`` in 1.22): a chain of
tests joined by ``&&``, the event's own among them
(``"On"==""+p._customBlock_eventStatus()``), ending in a sequence::

    gates && (1==c.randomInt(1, ONE_IN) && (DropSomething(BOX, 1, …),
                                            OLA[29] = OLA[29] + 1,
                                            50 == OLA[29] && (OLA[325] = OLA[325] + 1, …)),
              D.contains(InventoryOrder, "Quest111") || DropSomething("Quest111", 1, …),
              …)

**The tokens are beside the roll, not after it**: each is dropped on any kill
the gates pass, unless its test (the item already held, or an account slot
set) holds.

The box is a literal (``"Quest109"``) up to 1.09; from 1.09a it is the
``Event_BoxDrop`` name (``x._customBlock_RunCodeOfType("Event_BoxDrop")``),
which ``event_names`` reads. The roll's bound is kept as the code writes it
and, where it has the shape every archived build uses
(``Math.max(a, a + Math.round(b*Math.floor(L/c) + d*Math.floor(L/e)))``), as its
numbers.
"""

from __future__ import annotations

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

#: The call that drops an item at the monster's feet.
DROP = "_customBlock_DropSomething"

#: The block that says whether an event runs, and the name block.
STATUS, NAMES = "_customBlock_eventStatus", "_customBlock_RunCodeOfType"

#: The name the box goes under from 1.09a.
BOX_NAME = "Event_BoxDrop"

#: The operator that joins the gates.
AND = "&&"


def read_event_box_drop(root: Node, source: bytes) -> Record:
    """The drop the event status test guards.

    Raises:
        FactNotFound: If no drop is guarded by the status test, or more than one is.
    """
    guarded = [
        one
        for one in matches(
            root,
            "((call_expression function: (member_expression property: (property_identifier) @f)"
            ' arguments: (arguments . (_) @item)) @drop (#eq? @f "' + DROP + '"))',
        )
        if box_of(one["item"], source) is not None
        and _status_guarded(one["drop"], source)
        and _gates(one["drop"], source)[1] is not None
    ]
    if len(guarded) != 1:
        raise FactNotFound(f"{len(guarded)} rolled drops are guarded by {STATUS}, not one")
    drop, item = guarded[0]["drop"], guarded[0]["item"]
    box = box_of(item, source)
    gates, roll = _gates(drop, source)
    assert box is not None and roll is not None
    bound = roll.child_by_field_name("arguments")
    one_in = bound.named_children[1] if bound is not None and len(bound.named_children) == 2 else None
    if one_in is None:
        raise FactNotFound(f"`{text_of(roll, source)}` is not randomInt(1, n)")
    one_in = _whole(one_in, source)
    record: dict[str, Any] = {
        "place": place_of(behaviour_prototypes(root, source), drop, source),
        "gates": [text_of(one, source) for one in gates],
        "one_in": text_of(unwrapped(one_in), source),
        "one_in_terms": _terms(unwrapped(one_in), source),
        "caps": [cap for cap in (_cap(one, source) for one in gates) if cap is not None],
        "level_above": next(
            (level for level in (_level(one, source) for one in gates) if level is not None), None
        ),
        **box,
        **_after_drop(drop, source),
        "tokens": _tokens(roll, source),
    }
    return record


def box_of(item: Node, source: bytes) -> dict[str, str] | None:
    """``{"item": …}`` for a literal item, ``{"item_from": "Event_BoxDrop"}`` for the event's box by name."""
    item = unwrapped(item)
    if item.type == "string":
        value = literal(item, source)
        return {"item": value} if isinstance(value, str) else None
    named = matches(
        item,
        "((call_expression function: (member_expression property: (property_identifier) @f)"
        ' arguments: (arguments (string (string_fragment) @key))) (#eq? @f "' + NAMES + '"))',
    )
    if len(named) == 1 and text_of(named[0]["key"], source) == BOX_NAME:
        return {"item_from": BOX_NAME}
    return None


def _conjuncts(node: Node, source: bytes) -> list[Node]:
    """The tests an ``&&`` chain joins, left to right."""
    node = unwrapped(node)
    operator = node.child_by_field_name("operator") if node.type == "binary_expression" else None
    if operator is not None and text_of(operator, source) == AND:
        left, right = node.child_by_field_name("left"), node.child_by_field_name("right")
        assert left is not None and right is not None
        return [*_conjuncts(left, source), *_conjuncts(right, source)]
    return [node]


def _guards(node: Node, source: bytes) -> list[Node]:
    """Every test on the left of an ``&&`` whose right holds ``node``, nearest last.

    The climb passes through parentheses and sequences, since the minifier folds
    whole statements into one; it stops at anything else.
    """
    found: list[Node] = []
    current = node
    while current.parent is not None:
        parent = current.parent
        if parent.type in ("parenthesized_expression", "sequence_expression"):
            current = parent
            continue
        operator = parent.child_by_field_name("operator") if parent.type == "binary_expression" else None
        if operator is None or text_of(operator, source) != AND or parent.child_by_field_name("right") != current:
            break
        left = parent.child_by_field_name("left")
        assert left is not None
        found = [*_conjuncts(left, source), *found]
        current = parent
    return found


def _status_guarded(drop: Node, source: bytes) -> bool:
    return any(STATUS in text_of(one, source) for one in _guards(drop, source))


def _gates(drop: Node, source: bytes) -> tuple[list[Node], Node | None]:
    """The drop's gates, the roll apart: ``(gates, randomInt(1, n))``."""
    gates: list[Node] = []
    roll: Node | None = None
    for test in _guards(drop, source):
        draw = _roll_of(test, source)
        if draw is not None and roll is None:
            roll = draw
        else:
            gates.append(test)
    return gates, roll


def _roll_of(test: Node, source: bytes) -> Node | None:
    """``c.randomInt(1, n)`` where ``test`` is ``1 == c.randomInt(1, n)``."""
    test = unwrapped(test)
    if test.type != "binary_expression" or text_of(test.child_by_field_name("operator") or test, source) != "==":
        return None
    left, right = test.child_by_field_name("left"), test.child_by_field_name("right")
    if left is None or right is None or text_of(left, source) != "1" or right.type != "call_expression":
        return None
    callee = right.child_by_field_name("function")
    return right if callee is not None and text_of(callee, source).endswith("randomInt") else None


def _whole(node: Node, source: bytes) -> Node:
    """``x`` where ``node`` is ``0|x``, the truncation to a whole number."""
    node = unwrapped(node)
    operator = node.child_by_field_name("operator") if node.type == "binary_expression" else None
    left, right = node.child_by_field_name("left"), node.child_by_field_name("right")
    if (
        operator is not None
        and text_of(operator, source) == "|"
        and left is not None
        and right is not None
        and text_of(left, source) == "0"
    ):
        return unwrapped(right)
    return node


def _terms(bound: Node, source: bytes) -> dict[str, Any] | None:
    """``Math.max(a, a + Math.round(b*Math.floor(L/c) + d*Math.floor(L/e) + …))`` as its numbers.

    The level ``L`` is the character's (``Lv0[0]``, whose index is not one of the
    numbers) or that level held under a cap, ``Math.min(cap, Lv0[0])``, which is
    kept as ``level_cap``. Any other shape is None, and the bound stays as text.
    """
    bound = unwrapped(bound)
    arguments = bound.child_by_field_name("arguments")
    if not text_of(bound, source).startswith("Math.max(") or arguments is None or len(arguments.named_children) != 2:
        return None
    least, rest = (unwrapped(one) for one in arguments.named_children)
    left, right = rest.child_by_field_name("left"), rest.child_by_field_name("right")
    if least.type != "number" or left is None or right is None or unwrapped(left).type != "number":
        return None
    if not text_of(right, source).startswith("Math.round("):
        return None
    steps: list[dict[str, Any]] = []
    caps: set[Any] = set()
    for one in matches(right, '((call_expression function: (_) @f arguments: (arguments . (_) @over .)) @call (#eq? @f "Math.floor"))'):
        over = unwrapped(one["over"])
        level, per = over.child_by_field_name("left"), over.child_by_field_name("right")
        if over.type != "binary_expression" or level is None or per is None or unwrapped(per).type != "number":
            return None
        level = unwrapped(level)
        if text_of(level, source).startswith("Math.min("):
            held = level.child_by_field_name("arguments")
            if held is None or len(held.named_children) != 2 or unwrapped(held.named_children[0]).type != "number":
                return None
            caps.add(literal(held.named_children[0], source))
            level = unwrapped(held.named_children[1])
        else:
            caps.add(None)
        if '"Lv0")[0]' not in text_of(level, source):
            return None
        times = one["call"].parent
        factor = times.child_by_field_name("left") if times is not None and times.type == "binary_expression" else None
        if times is None or factor is None or unwrapped(factor).type != "number" or times.child_by_field_name("right") != one["call"]:
            return None
        steps.append({"times": literal(factor, source), "per_levels": literal(per, source)})
    numbers = [
        one["n"] for one in matches(bound, "((number) @n)")
        if not (one["n"].parent is not None and one["n"].parent.type == "subscript_expression")
    ]
    cap = next(iter(caps)) if len(caps) == 1 else None
    if not steps or len(caps) != 1 or len(numbers) != 2 + 2 * len(steps) + (len(steps) if cap is not None else 0):
        return None
    floor, base = literal(least, source), literal(left, source)
    if floor != base:
        return None
    return {"at_least": floor, "base": base, "steps": steps, **({"level_cap": cap} if cap is not None else {})}


def _cap(test: Node, source: bytes) -> dict[str, Any] | None:
    """``{"slot": 29, "below": 50}`` where ``test`` is ``50 > OLA[29]``."""
    test = unwrapped(test)
    if test.type != "binary_expression" or text_of(test.child_by_field_name("operator") or test, source) != ">":
        return None
    left, right = test.child_by_field_name("left"), test.child_by_field_name("right")
    if left is None or right is None or unwrapped(left).type != "number":
        return None
    slots = [account_slot(one["s"], source) for one in matches(right, "((subscript_expression) @s)")]
    slots = [one for one in slots if one is not None]
    return {"slot": slots[0], "below": literal(left, source)} if len(slots) == 1 else None


def _level(test: Node, source: bytes) -> Any:
    """``12`` where ``test`` is ``12 < Lv0[0]``, the character's level."""
    test = unwrapped(test)
    if test.type != "binary_expression" or text_of(test.child_by_field_name("operator") or test, source) != "<":
        return None
    left, right = test.child_by_field_name("left"), test.child_by_field_name("right")
    if left is None or right is None or unwrapped(left).type != "number":
        return None
    return literal(left, source) if '"Lv0")[0]' in text_of(right, source) else None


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


def _after_drop(drop: Node, source: bytes) -> dict[str, Any]:
    """What the dropping arm does beside the drop: slots raised, and what the cap day adds."""
    sequence = drop.parent
    if sequence is None or sequence.type != "sequence_expression":
        return {"on_drop": {}, "at_cap": None}
    while sequence.parent is not None and sequence.parent.type == "sequence_expression":
        sequence = sequence.parent
    on_drop: dict[str, float] = {}
    at_cap: dict[str, Any] | None = None
    for one in _elements(sequence):
        if one == drop:
            continue
        tests = _conjuncts(one, source)
        if len(tests) == 2 and unwrapped(tests[0]).type == "binary_expression":
            test = unwrapped(tests[0])
            left, right = test.child_by_field_name("left"), test.child_by_field_name("right")
            slot = account_slot(right, source) if right is not None else None
            if left is not None and unwrapped(left).type == "number" and slot is not None:
                at_cap = {"slot": slot, "at": literal(left, source), "raises": _raises(tests[1], source)}
                continue
        for key, added in _raises(one, source).items():
            on_drop[key] = on_drop.get(key, 0) + added
    return {"on_drop": on_drop, "at_cap": at_cap}


def _elements(sequence: Node) -> list[Node]:
    """The expressions a (right-nested) sequence joins, in order."""
    found: list[Node] = []
    for child in sequence.named_children:
        if child.type == "sequence_expression":
            found += _elements(child)
        else:
            found.append(child)
    return found


def _tokens(roll: Node, source: bytes) -> list[dict[str, Any]]:
    """The other drops in the sequence the roll sits in, each with the test that withholds it."""
    current = roll
    while current.parent is not None and current.parent.type not in ("sequence_expression",):
        current = current.parent
    sequence = current.parent
    if sequence is None:
        return []
    while sequence.parent is not None and sequence.parent.type == "sequence_expression":
        sequence = sequence.parent
    tokens: list[dict[str, Any]] = []
    for one in _elements(sequence):
        one = unwrapped(one)
        operator = one.child_by_field_name("operator") if one.type == "binary_expression" else None
        if operator is None or text_of(operator, source) != "||":
            continue
        unless, then = one.child_by_field_name("left"), one.child_by_field_name("right")
        assert unless is not None and then is not None
        drops = matches(
            then,
            "((call_expression function: (member_expression property: (property_identifier) @f)"
            ' arguments: (arguments . (string) @item)) (#eq? @f "' + DROP + '"))',
        )
        for drop in drops:
            sets = {
                str(slot): literal(value, source)
                for slot, value in _set_slots(then, source)
            }
            tokens.append(
                {"item": literal(drop["item"], source), "unless": text_of(unless, source), "sets": sets}
            )
    return tokens


def _set_slots(node: Node, source: bytes) -> list[tuple[int, Node]]:
    """The account slots ``node`` sets to a literal number."""
    found: list[tuple[int, Node]] = []
    for one in matches(node, "((assignment_expression right: (number) @value) @set)"):
        left = one["set"].child_by_field_name("left")
        slot = account_slot(left, source) if left is not None else None
        if slot is not None:
            found.append((slot, one["value"]))
    return found


class Step(Model):
    """One of ``OneInTerms.steps``."""

    times: int
    per_levels: int


class OneInTerms(Model):
    """``EventBoxDropRecord.one_in_terms``."""

    at_least: int
    base: int
    steps: list[Step]
    #: The level the bound stops rising at (``Math.min(cap, level)``, 1.24 on), where it has one.
    level_cap: int | None = None


class Cap(Model):
    """One of ``EventBoxDropRecord.caps``."""

    slot: int
    below: int


class AtCap(Model):
    """``EventBoxDropRecord.at_cap``."""

    slot: int
    at: int
    raises: dict[str, float]


class Token(Model):
    """One of ``EventBoxDropRecord.tokens``."""

    item: str
    unless: str
    sets: dict[str, int]


class EventBoxDropRecord(Model):
    """The ``event_box_drop`` record."""

    place: str
    gates: list[str]
    one_in: str
    #: None where the bound has a shape :func:`_terms` does not read; ``one_in`` keeps its text.
    one_in_terms: OneInTerms | None = None
    caps: list[Cap]
    level_above: int | None
    item_from: str | None = None
    on_drop: dict[str, float]
    at_cap: AtCap
    tokens: list[Token]
    item: str | None = None


EVENT_BOX_DROP = Fact(
    name="event_box_drop",
    at=WHOLE_FILE,
    about="the event box monsters drop: its gates, roll, daily cap and the tokens beside it",
    read=read_event_box_drop,
    gives=EventBoxDropRecord,
)
