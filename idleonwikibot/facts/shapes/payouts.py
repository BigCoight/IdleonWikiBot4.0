"""Holes that read what code hands out: the items it drops, the account slots
it raises or sets, and where it is; and what a server-held payout spends.

Each reads the bundle's syntax tree around the hole's code (``read_in``), through
the helpers of :mod:`core.extract.code_literals` and :mod:`core.extract.code_reads`.
"""

from __future__ import annotations

from dataclasses import dataclass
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
from idleonwikibot.core.extract.code_reads import raises
from idleonwikibot.core.extract.facts import remembered
from idleonwikibot.core.logic.canonical import Canon, text
from idleonwikibot.facts.shapes.holes import HoleRefused
from idleonwikibot.facts.shapes.inside import Around

#: Every call of a block, with its first two arguments.
CALLED = (
    "((call_expression function: (member_expression property: (property_identifier) @f)"
    ' arguments: (arguments . (_) @first . (_) @second)) @call (#eq? @f "_customBlock_{block}"))'
)


def syntax_of(node: Canon, root: Node) -> Node:
    """The syntax node of the bundle spanning ``node``'s code.

    Raises:
        HoleRefused: If no node of the bundle spans it.
    """
    found = root.descendant_for_byte_range(node.start, node.end)
    if found is None:
        raise HoleRefused(f"`{text(node)[:60]}` is in no node of the bundle")
    return found


def loop_count(loop: Node, source: bytes) -> int | None:
    """``N`` where a loop's condition is ``N > i``; None for another."""
    condition = loop.child_by_field_name("condition")
    if condition is not None and condition.type == "expression_statement" and condition.named_children:
        condition = condition.named_children[0]
    test = unwrapped(condition) if condition is not None else None
    if test is None or test.type != "binary_expression" or text_of(test.child_by_field_name("operator") or test, source) != ">":
        return None
    left = test.child_by_field_name("left")
    value = literal(left, source) if left is not None and left.type == "number" else None
    return value if isinstance(value, int) else None


def times_run(node: Node, top: Node, source: bytes) -> int | str:
    """The product of the counts of the loops around ``node`` inside ``top``;
    where a loop's count is not a whole literal, that loop's code."""
    times: int | str = 1
    current = node.parent
    while current is not None and current != top.parent:
        if current.type == "for_statement":
            count = loop_count(current, source)
            times = times * count if isinstance(times, int) and count is not None else text_of(current, source)[:80]
        current = current.parent
    return times


@dataclass(frozen=True, slots=True)
class Place(Around):
    """Where the code is: ``<behaviour>.<method>``
    (:func:`core.extract.code_literals.place_of`)."""

    def read_in(self, node: Canon, source: bytes, root: Node) -> str:
        prototypes = remembered(("prototypes", root.start_byte, root.end_byte), lambda: behaviour_prototypes(root, source))
        return place_of(prototypes, syntax_of(node, root), source)

    def describe(self) -> str:
        return "where the code is"


@dataclass(frozen=True, slots=True)
class Drops(Around):
    """Every call of ``block`` in the code given an item literal, as ``[{"item",
    "quantity", "times"}]`` in the code's order: the quantity a number, or the
    code's text where it computes one; ``times`` as :func:`times_run`."""

    block: str = "DropSomething"

    def read_in(self, node: Canon, source: bytes, root: Node) -> list[dict[str, Any]]:
        top = syntax_of(node, root)
        found: list[dict[str, Any]] = []
        for one in matches(top, CALLED.replace("{block}", self.block)):
            if one["first"].type != "string":
                continue
            quantity = unwrapped(one["second"])
            found.append({
                "item": literal(one["first"], source),
                "quantity": literal(quantity, source) if quantity.type == "number" else text_of(quantity, source),
                "times": times_run(one["call"], top, source),
            })
        return found

    def describe(self) -> str:
        return f"the items {self.block} drops"


@dataclass(frozen=True, slots=True)
class Raised(Around):
    """The account slots the code raises by a literal, by slot (:func:`core.extract.code_reads.raises`);
    of a run of code, each item's raises summed."""

    def read_in(self, node: Canon, source: bytes, root: Node) -> dict[str, float]:
        found: dict[str, float] = {}
        for one in node.children if node.kind in {"block", "seq"} else (node,):
            for slot, added in raises(syntax_of(one, root), source).items():
                found[slot] = found.get(slot, 0) + added
        return found

    def describe(self) -> str:
        return "the account slots it raises"


@dataclass(frozen=True, slots=True)
class SlotSets(Around):
    """The account slots the code sets to a number, by slot, in the code's order."""

    def read_in(self, node: Canon, source: bytes, root: Node) -> dict[str, Any]:
        found: dict[str, Any] = {}
        for one in matches(syntax_of(node, root), "((assignment_expression right: (number) @value) @set)"):
            left = one["set"].child_by_field_name("left")
            slot = account_slot(left, source) if left is not None else None
            if slot is not None:
                found[str(slot)] = literal(one["value"], source)
        return found

    def describe(self) -> str:
        return "the account slots it sets"


#: The block that names a thing by its kind, and the name the event's box goes under from 1.09a.
NAMES, BOX_NAME = "_customBlock_RunCodeOfType", "Event_BoxDrop"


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


@dataclass(frozen=True, slots=True)
class ServerPayout(Around):
    """What code pays out of a server string's fields, each amount as the code
    writes it with every read of a field shown ``<server>[n]``:
    ``{"drops": [{item or item_from or item_computed, "quantity", "times"}],
    "raises": {slot: amount}}``. ``times`` is the count of the loops around a
    drop, or the drop's code where a loop's count is computed; an amount raised
    is what the code adds to the slot, or the whole value it sets."""

    server: str

    def field(self) -> str:
        """A read of one of the string's fields: ``getServerVarLoadString(server).split(",")[n]``."""
        return (
            "((subscript_expression object: (call_expression function: (member_expression object:"
            " (call_expression arguments: (arguments (string (string_fragment) @var))) property:"
            ' (property_identifier) @split)) index: (number) @at) @field (#eq? @var "'
            + self.server + '") (#eq? @split "split"))'
        )

    def read_in(self, node: Canon, source: bytes, root: Node) -> dict[str, Any]:
        arm = syntax_of(node, root)
        drops: list[dict[str, Any]] = []
        for one in matches(arm, CALLED.replace("{block}", "DropSomething")):
            box = box_of(one["first"], source) or {"item_computed": self.shown(one["first"], source)}
            times = times_run(one["call"], arm, source)
            drops.append({**box, "quantity": self.shown(one["second"], source),
                          "times": times if isinstance(times, int) else text_of(one["call"], source)[:80]})
        raised: dict[str, str] = {}
        for one in matches(arm, "((assignment_expression) @set)"):
            left, right = one["set"].child_by_field_name("left"), one["set"].child_by_field_name("right")
            slot = account_slot(left, source) if left is not None else None
            if slot is not None and right is not None:
                raised[str(slot)] = self.shown(_added(right, slot, source), source)
        return {"drops": drops, "raises": raised}

    def shown(self, node: Node, source: bytes) -> str:
        """``node``'s code with each read of a field, and the ``asNumber`` around it, written ``<server>[n]``."""
        replaced: list[tuple[int, int, str]] = []
        for one in matches(node, self.field()):
            target = one["field"]
            wrapper = target.parent.parent if target.parent is not None else None
            arguments = wrapper.child_by_field_name("arguments") if wrapper is not None and wrapper.type == "call_expression" else None
            callee = wrapper.child_by_field_name("function") if arguments is not None and wrapper is not None else None
            if arguments is not None and len(arguments.named_children) == 1 and callee is not None and text_of(callee, source).endswith("asNumber"):
                target = wrapper  # type: ignore[assignment]
            replaced.append((target.start_byte, target.end_byte, f"{self.server}[{text_of(one['at'], source)}]"))
        written, at = b"", node.start_byte
        for start, end, shown in sorted(replaced):
            if start < at:
                continue
            written += source[at:start] + shown.encode()
            at = end
        return (written + source[at:node.end_byte]).decode("utf-8", errors="replace")

    def describe(self) -> str:
        return f"what is paid out of {self.server}"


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


@dataclass(frozen=True, slots=True)
class Box(Around):
    """An item the code drops, as :func:`box_of` names it: ``{"item": ...}`` or
    ``{"item_from": "Event_BoxDrop"}``; anything else refuses."""

    def read_in(self, node: Canon, source: bytes, root: Node) -> dict[str, str]:
        found = box_of(syntax_of(node, root), source)
        if found is None:
            raise HoleRefused(f"`{text(node)[:60]}` is no item or event box")
        return found

    def describe(self) -> str:
        return "an item or the event's box"
