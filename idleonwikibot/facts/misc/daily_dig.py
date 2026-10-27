"""The Daily Dig: what each kind of buried treasure pays, and the server fields it reads.

Typing ``dig`` in chat while an event runs (``ActorEvents_91`` in 1.22) reads
the server string ``EventFun``, split on commas, and tests the player against
it: the treasure's id, map, node and position, then its **kind**, field 4, and
its **amount**, field 5::

    if (0 == Math.floor(EventFun[4] / 1)) for (e = 0; 25 > e;) DropSomething("PremiumGem", Math.floor(EventFun[5] / 25), …)
    else 1 == Math.floor(EventFun[4] / 1) ? (OptionsListAccount[325] += EventFun[5]) : …

The day's values are the server's, not the build's. What the build holds is
the meaning of each kind: what it drops or raises, and how the amount is
spent. Each payout is kept as the code writes it, with every read of a field
shown as ``EventFun[n]``; the tests on the way to the treasure are kept the same
way.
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
    text_of,
    unwrapped,
)
from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.facts.misc.event_box_drop import box_of
from idleonwikibot.models._core.base import Model

#: The server string the dig reads.
SERVER = "EventFun"

#: The call that drops an item.
DROP = "_customBlock_DropSomething"

#: A read of one of the string's fields: ``u.getServerVarLoadString("EventFun").split(",")[n]``.
FIELD = (
    "((subscript_expression object: (call_expression function: (member_expression object:"
    " (call_expression arguments: (arguments (string (string_fragment) @var))) property:"
    ' (property_identifier) @split)) index: (number) @at) @field (#eq? @var "'
    + SERVER
    + '") (#eq? @split "split"))'
)


def read_daily_dig(root: Node, source: bytes) -> Record:
    """Each kind the dig tests field ``kind`` for, and what it pays.

    Raises:
        FactNotFound: If no field of the string is tested against several kinds.
    """
    reads = matches(root, FIELD)
    if not reads:
        raise FactNotFound(f"nothing reads {SERVER}")
    tests: list[tuple[Node, int, Any]] = []
    for read in reads:
        test = _kind_test(read["field"], source)
        if test is not None:
            tests.append((test[0], int(literal(read["at"], source)), test[1]))
    if not tests:
        raise FactNotFound(f"no field of {SERVER} is tested against a number")
    kind, _ = Counter(field for _, field, _ in tests).most_common(1)[0]
    kinds: list[dict[str, Any]] = []
    for arm, field, number in tests:
        if field != kind:
            continue
        kinds.append({"kind": number, **_payout(arm, source)})
    first = min((one[0] for one in tests), key=lambda node: node.start_byte)
    return {
        "place": place_of(behaviour_prototypes(root, source), first, source),
        "kind_field": kind,
        "fields_read": sorted({int(literal(one["at"], source)) for one in reads}),
        "kinds": sorted(kinds, key=lambda one: one["kind"]),
    }


def _kind_test(read: Node, source: bytes) -> tuple[Node, Any] | None:
    """``(arm, n)`` where ``read`` sits in a test ``n == Math.floor(…/1)`` guarding ``arm``."""
    current = read
    while current.parent is not None and current.type != "binary_expression":
        current = current.parent
    while current.parent is not None and current.parent.type in (
        "call_expression",
        "arguments",
        "binary_expression",
        "parenthesized_expression",
    ):
        parent = current.parent
        operator = parent.child_by_field_name("operator") if parent.type == "binary_expression" else None
        if operator is not None and text_of(operator, source) == "==":
            current = parent
            break
        current = parent
    test = current
    operator = test.child_by_field_name("operator") if test.type == "binary_expression" else None
    left = test.child_by_field_name("left") if test.type == "binary_expression" else None
    if operator is None or text_of(operator, source) != "==" or left is None or left.type != "number":
        return None
    holder = test.parent
    while holder is not None and holder.type in ("sequence_expression", "parenthesized_expression"):
        holder = holder.parent
    if holder is None:
        return None
    if holder.type in ("if_statement", "ternary_expression"):
        arm = holder.child_by_field_name("consequence")
    elif holder.type == "binary_expression" and text_of(holder.child_by_field_name("operator") or holder, source) == "&&":
        arm = holder.child_by_field_name("right")
    else:
        return None
    return (arm, literal(left, source)) if arm is not None else None


def _payout(arm: Node, source: bytes) -> dict[str, Any]:
    """The drops and account raises of one kind, each as the code writes it."""
    drops: list[dict[str, Any]] = []
    for one in matches(
        arm,
        "((call_expression function: (member_expression property: (property_identifier) @f)"
        ' arguments: (arguments . (_) @item . (_) @quantity)) @call (#eq? @f "' + DROP + '"))',
    ):
        box = box_of(one["item"], source) or {"item_computed": _shown(one["item"], source)}
        drops.append(
            {
                **box,
                "quantity": _shown(one["quantity"], source),
                "times": _times(one["call"], arm, source),
            }
        )
    raises: dict[str, str] = {}
    for one in matches(arm, "((assignment_expression) @set)"):
        left, right = one["set"].child_by_field_name("left"), one["set"].child_by_field_name("right")
        slot = account_slot(left, source) if left is not None else None
        if slot is not None and right is not None:
            raises[str(slot)] = _shown(_added(right, slot, source), source)
    return {"drops": drops, "raises": raises}


def _added(value: Node, slot: int, source: bytes) -> Node:
    """``x`` where ``value`` is the slot plus ``x``, rounded or not; else ``value``."""
    inner = unwrapped(value)
    if inner.type == "call_expression":
        arguments = inner.child_by_field_name("arguments")
        if arguments is not None and len(arguments.named_children) == 1:
            inner = unwrapped(arguments.named_children[0])
    if inner.type != "binary_expression" or text_of(inner.child_by_field_name("operator") or inner, source) != "+":
        return value
    left, right = inner.child_by_field_name("left"), inner.child_by_field_name("right")
    if left is None or right is None:
        return value
    reads = [account_slot(one["s"], source) for one in matches(left, "((subscript_expression) @s)")]
    return right if slot in reads else value


def _times(node: Node, top: Node, source: bytes) -> int | str:
    """The literal count of the loops around ``node`` inside ``top``, or the loop's code."""
    times: int | str = 1
    current = node.parent
    while current is not None and current != top.parent:
        if current.type == "for_statement":
            condition = current.child_by_field_name("condition")
            if condition is not None and condition.type == "expression_statement" and condition.named_children:
                condition = condition.named_children[0]
            test = unwrapped(condition) if condition is not None else None
            left = test.child_by_field_name("left") if test is not None and test.type == "binary_expression" else None
            count = literal(left, source) if left is not None and left.type == "number" else None
            times = times * count if isinstance(times, int) and isinstance(count, int) else "loop"
        current = current.parent
    if times == "loop":
        return text_of(node, source)[:80]
    return times


def _shown(node: Node, source: bytes) -> str:
    """``node``'s code with each read of a field written ``EventFun[n]``.

    A field read is usually wrapped as ``c.asNumber(…)``; the wrapper goes with it.
    """
    replaced: list[tuple[int, int, str]] = []
    for one in matches(node, FIELD):
        target = one["field"]
        wrapper = target.parent.parent if target.parent is not None else None
        if wrapper is not None and wrapper.type == "call_expression" and len(wrapper.child_by_field_name("arguments").named_children) == 1:  # type: ignore[union-attr]
            callee = wrapper.child_by_field_name("function")
            if callee is not None and text_of(callee, source).endswith("asNumber"):
                target = wrapper
        replaced.append((target.start_byte, target.end_byte, f"{SERVER}[{text_of(one['at'], source)}]"))
    text = b""
    at = node.start_byte
    for start, end, shown in sorted(replaced):
        if start < at:
            continue
        text += source[at:start] + shown.encode()
        at = end
    text += source[at : node.end_byte]
    return text.decode("utf-8", errors="replace")


class Drop(Model):
    """One of ``Kind.drops``."""

    item: str | None = None
    quantity: str
    times: int
    item_from: str | None = None


class Kind(Model):
    """One of ``DailyDigRecord.kinds``."""

    kind: int
    drops: list[Drop]
    raises: dict[str, str]


class DailyDigRecord(Model):
    """The ``daily_dig`` record."""

    place: str
    kind_field: int
    fields_read: list[int]
    kinds: list[Kind]


DAILY_DIG = Fact(
    name="daily_dig",
    at=WHOLE_FILE,
    about="the Daily Dig: what each kind of treasure pays, by the server's EventFun fields",
    read=read_daily_dig,
    gives=DailyDigRecord,
)
