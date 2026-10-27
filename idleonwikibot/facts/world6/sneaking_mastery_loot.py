"""The sneaking loot a Sneak Mastery rank adds to the floors.

The floors' loot lists are ``NinjaInfo[12 + floor]``, item id and chance
alternating. The game adds more to them when it loads, inside
``_customBlock_changemonsterDEF``, once the account's Sneak Mastery rank
(an ``OptionsListAccount`` slot) is high enough::

    1<=c.asNumber(G("OptionsListAccount")[231])&&(
        14>CL.NinjaInfo[13].length&&(e=CL.NinjaInfo[13],t=CL.NinjaInfo[13].length-2,
            e.splice(t,0,"NjGem0"),e=CL.NinjaInfo[13],t=...,e.splice(t,0,"0.08")),
        ...,
        0<m._customBlock_Thingies("hasClassTypeN",29,0)&&(... "NjGem6" ... "0.08" ...))

so each item is a ``splice`` of its id and then of its chance into one list, under
a rank test and, for some, a test that a character of one class is on the
account. The list is the one the splicing variable was last set to.
"""

from __future__ import annotations

from pydantic import Field
from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import (
    account_slot,
    literal,
    matches,
    text_of,
    unwrapped,
)
from idleonwikibot.core.extract.facts import Block, Fact, FactNotFound, Record
from idleonwikibot.models._core.base import Model

#: The loot lists, ``NinjaInfo[FIRST_LIST + floor]``.
LOOT_LIST = "NinjaInfo"

#: The class test's name in ``_customBlock_Thingies``.
CLASS_TEST = "hasClassTypeN"


def read_mastery_loot(root: Node, source: bytes) -> Record:
    """Every item a mastery rank splices into a loot list, with its chance.

    Raises:
        FactNotFound: If no splice sits under a rank test, the rank tests read
            more than one account slot, or a list's splices do not alternate
            item and chance.
    """
    lists = _list_assignments(root, source)
    splices = matches(
        root,
        "((call_expression function: (member_expression object: (identifier) @var"
        " property: (property_identifier) @method) arguments: (arguments) @args) @call"
        ' (#eq? @method "splice"))',
    )
    found: list[dict[str, object]] = []
    slots: set[int] = set()
    for splice in sorted(splices, key=lambda one: one["call"].start_byte):
        arguments = splice["args"].named_children
        if len(arguments) != 3 or unwrapped(arguments[2]).type != "string":
            continue
        rank = _rank(splice["call"], source)
        if rank is None:
            continue
        slot, needed = rank
        slots.add(slot)
        variable = text_of(splice["var"], source)
        before = [
            index
            for at, name, index in lists
            if name == variable and at < splice["call"].start_byte
        ]
        if not before:
            raise FactNotFound(
                f"`{variable}.splice` at {splice['call'].start_byte} has no list assigned before it"
            )
        index = before[-1]
        found.append(
            {
                "rank": needed,
                "list": index,
                "value": str(literal(arguments[2], source)),
                "class_type": _class(splice["call"], source),
            }
        )
    if not found:
        raise FactNotFound(
            "no splice into a loot list sits under a Sneak Mastery rank test"
        )
    if len(slots) != 1:
        raise FactNotFound(f"the rank tests read account slots {sorted(slots)}")
    return {"rank_slot": slots.pop(), "loot": _paired(found)}


def _list_assignments(root: Node, source: bytes) -> list[tuple[int, str, int]]:
    """``(byte, variable, n)`` for every ``variable = ....NinjaInfo[n]``, in order."""
    out = []
    for one in matches(
        root,
        "((assignment_expression left: (identifier) @var right: (subscript_expression"
        " object: (member_expression property: (property_identifier) @list) index: (number) @index)) @set"
        f' (#eq? @list "{LOOT_LIST}"))',
    ):
        index = literal(one["index"], source)
        if isinstance(index, int):
            out.append((one["set"].start_byte, text_of(one["var"], source), index))
    return sorted(out)


def _guards(node: Node) -> list[Node]:
    """The left sides of the ``&&`` expressions ``node`` is the right side of, nearest first."""
    out = []
    child, parent = node, node.parent
    while parent is not None:
        if parent.type == "binary_expression":
            operator = parent.child_by_field_name("operator")
            right = parent.child_by_field_name("right")
            left = parent.child_by_field_name("left")
            if (
                operator is not None
                and operator.type == "&&"
                and right is not None
                and left is not None
                and right.start_byte <= child.start_byte
                and child.end_byte <= right.end_byte
            ):
                out.append(left)
        child, parent = parent, parent.parent
    return out


def _rank(call: Node, source: bytes) -> tuple[int, int] | None:
    """``(slot, n)`` of the nearest ``n <= c.asNumber(OptionsListAccount[slot])`` guarding ``call``."""
    for guard in _guards(call):
        guard = unwrapped(guard)
        if guard.type != "binary_expression":
            continue
        operator = guard.child_by_field_name("operator")
        left, right = (
            guard.child_by_field_name("left"),
            guard.child_by_field_name("right"),
        )
        if (
            operator is None
            or text_of(operator, source) != "<="
            or left is None
            or right is None
        ):
            continue
        if unwrapped(left).type != "number" or unwrapped(right).type != "call_expression":
            continue
        arguments = unwrapped(right).child_by_field_name("arguments")
        inner = arguments.named_children if arguments is not None else []
        slot = account_slot(inner[0], source) if len(inner) == 1 else None
        needed = literal(left, source)
        if slot is not None and isinstance(needed, int):
            return slot, needed
    return None


def _class(call: Node, source: bytes) -> int | None:
    """``k`` of the nearest ``0 < ..._customBlock_Thingies("hasClassTypeN", k, 0)`` guarding ``call``."""
    for guard in _guards(call):
        tests = matches(
            guard,
            "((call_expression function: (member_expression property: (property_identifier) @f)"
            " arguments: (arguments (string (string_fragment) @name) (number) @class))"
            f' (#eq? @f "_customBlock_Thingies") (#eq? @name "{CLASS_TEST}"))',
        )
        if tests:
            value = literal(tests[0]["class"], source)
            return value if isinstance(value, int) else None
    return None


def _paired(found: list[dict[str, object]]) -> list[dict[str, object]]:
    """Each item spliced, with the chance spliced after it into the same list."""
    out: list[dict[str, object]] = []
    waiting: dict[int, dict[str, object]] = {}
    for one in found:
        index = one["list"]
        assert isinstance(index, int)
        value = str(one["value"])
        try:
            chance = float(value)
        except ValueError:
            if index in waiting:
                raise FactNotFound(
                    f"NinjaInfo[{index}]: {waiting[index]['item']} has no chance before {value}"
                ) from None
            waiting[index] = {
                "rank": one["rank"],
                "list": index,
                "item": value,
                "class_type": one["class_type"],
            }
            continue
        item = waiting.pop(index, None)
        if item is None:
            raise FactNotFound(f"NinjaInfo[{index}]: the chance {value} follows no item")
        out.append({**item, "chance": chance})
    if waiting:
        raise FactNotFound(
            f"items with no chance: {sorted(str(one['item']) for one in waiting.values())}"
        )
    return out


class Loot(Model):
    """One of ``SneakingMasteryLootRecord.loot``."""

    rank: int
    list_: int = Field(alias='list')
    item: str
    class_type: int | None
    chance: float


class SneakingMasteryLootRecord(Model):
    """The ``sneaking_mastery_loot`` record."""

    rank_slot: int
    loot: list[Loot]


SNEAKING_MASTERY_LOOT = Fact(
    name="sneaking_mastery_loot",
    at=Block("changemonsterDEF"),
    about="the items a Sneak Mastery rank adds to the sneaking floors' loot, with their chances",
    read=read_mastery_loot,
    gives=SneakingMasteryLootRecord,
)
