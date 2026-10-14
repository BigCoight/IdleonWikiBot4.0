"""The drops a star sign's bonus rolls for: Time Candy on an AFK claim, an item on a kill.

A sign adds to a key (``DNSM.StarSigns.h.TimeCandy``, the ``star_sign_keys``
fact). Two kinds of code read such a key as a chance:

- **Candy**: ``H <= e._AwayTime / 3600 && randomFloatBetween(0, 100) < StarSigns.h.KEY
  && (..., DummyNumber = randomFloatBetween(0, 100), N1 > DummyNumber ? DummyText = "Timecandy4"
  : N2 > DummyNumber ? ... : DummyText = "Timecandy1")``: a claim of at least
  ``H`` hours rolls the key's percent, then a second roll picks the candy, each
  below its threshold, the last for the rest.
- **Item**: ``1 <= StarSigns.h.KEY && N == randomInt(lo, hi) && DropSomething("ITEM", ...)``:
  a kill drops the item one time in ``hi - lo + 1``.
"""

from __future__ import annotations

from typing import Any

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import unwrapped
from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.facts.shapes.anchors import Name, canonical_of, occurrences
from idleonwikibot.facts.shapes.holes import Code, Int, Number, Text
from idleonwikibot.facts.shapes.links import read_on
from idleonwikibot.models.base import Model

#: Where a sign's key is read.
KEYS = Name("StarSigns")
#: What the keys are read from.
READ = "DNSM.h.StarSigns.h."
NUMBER = Number(0, 1e12)
#: The key's read, as a chance in percent.
CHANCE = ("random.randomFloatBetween(0, 100) < $read", {"read": Code()})
#: The key's read, as a switch.
SWITCH = ("1 <= $read", {"read": Code()})
#: The claim's length.
HOURS = ("$hours <= $_._AwayTime / 3600", {"hours": NUMBER})
#: One candy's threshold.
BELOW = ("$below > DummyNumber", {"below": NUMBER})
#: One candy picked.
PICKED = ("DummyText = $item", {"item": Text()})
#: The kill roll.
ROLL = ("$_ == random.randomInt($low, $high)", {"low": Int(0, 10**12), "high": NUMBER})
#: The item the kill drops.
DROP = ("DropSomething($item, $$$)", {"item": Text()})


def _on(wanted: tuple[str, dict[str, Any]], node: Node) -> dict[str, Any] | None:
    """The holes of ``wanted`` read on ``node``'s canonical tree, or None."""
    return read_on(wanted[0], canonical_of(node), wanted[1])


def _key(found: dict[str, Any] | None) -> str | None:
    """The sign key a read names, or None for another read."""
    if found is None or not str(found["read"]).startswith(READ):
        return None
    key = str(found["read"]).removeprefix(READ)
    return key if key.isidentifier() else None


def _candy_item(found: dict[str, Any] | None) -> str | None:
    """The candy a pick names, or None for another pick."""
    return str(found["item"]) if found is not None and str(found["item"]).startswith("Timecandy") else None


def read_star_sign_drops(root: Node, source: bytes) -> Record:
    """Each candy roll (key, hours, odds) and each item drop (key, item, one in).

    Raises:
        FactNotFound: If a key's roll lacks its hours or its candies, or none is found.
    """
    candy: list[Record] = []
    items: list[Record] = []
    seen: set[tuple[int, int]] = set()
    for one in occurrences(root, source, KEYS):
        node = one
        while node.parent is not None and node.type != "binary_expression":
            node = node.parent
        if node.type != "binary_expression" or (node.start_byte, node.end_byte) in seen:
            continue
        seen.add((node.start_byte, node.end_byte))
        if (key := _key(_on(CHANCE, node))) is not None:
            candy.append(_candy(key, node, source))
        elif (key := _key(_on(SWITCH, node))) is not None:
            found = _item(key, node, source)
            if found is not None:
                items.append(found)
    if not candy and not items:
        raise FactNotFound("no star sign key is read as a chance")
    return {"candy": candy, "items": items}


def _all(root: Node, kind: str) -> list[Node]:
    """Every node of a kind under ``root``, in document order."""
    found, stack = [], [root]
    while stack:
        node = stack.pop()
        if node.type == kind:
            found.append(node)
        stack.extend(reversed(node.children))
    return found


def _candy(key: str, node: Node, source: bytes) -> Record:
    """The tests before the roll in its own ``&&`` chain, and the action after it."""
    tests: list[Node] = []
    action: Node | None = None
    child, parent = node, node.parent
    while action is None and parent is not None and parent.type in ("binary_expression", "parenthesized_expression"):
        if parent.type == "binary_expression" and _operator(parent) == "&&":
            if parent.child_by_field_name("right") == child:
                tests += _conjoined(unwrapped(_field(parent, "left")))
            else:
                action = _field(parent, "right")
        child, parent = parent, parent.parent
    hours = next((found["hours"] for test in tests if (found := _on(HOURS, test)) is not None), None)
    if hours is None or action is None:
        raise FactNotFound(f"the {key} roll has no claim length or no action")
    return {"key": key, "hours": hours, "odds": _odds(key, action)}


def _odds(key: str, action: Node) -> list[dict[str, float | str | None]]:
    """The first candy chain in the action: each candy and the roll it is below; the last below none."""
    for node in _all(action, "ternary_expression"):
        if _candy_item(_on(PICKED, unwrapped(_field(node, "consequence")))) is None:
            continue
        odds: list[dict[str, float | str | None]] = []
        current: Node = node
        while current.type == "ternary_expression":
            below = _on(BELOW, unwrapped(_field(current, "condition")))
            picked = _candy_item(_on(PICKED, unwrapped(_field(current, "consequence"))))
            if below is None or picked is None:
                raise FactNotFound(f'a {key} candy is not `N > DummyNumber ? DummyText = "..."`')
            odds.append({"item": picked, "below": below["below"]})
            current = unwrapped(_field(current, "alternative"))
        last = _candy_item(_on(PICKED, current))
        if last is None:
            raise FactNotFound(f"the {key} roll's last candy is not a candy")
        odds.append({"item": last, "below": None})
        return odds
    raise FactNotFound(f"the {key} roll picks no candy")


def _item(key: str, node: Node, source: bytes) -> Record | None:
    """The roll and the drop in the switch's ``&&`` chain; ``None`` where the chain has neither."""
    top: Node = node
    while top.parent is not None and (top.parent.type == "parenthesized_expression" or (
            top.parent.type == "binary_expression" and _operator(top.parent) == "&&")):
        top = top.parent
    parts = _conjoined(unwrapped(top))
    roll = next((found for part in parts if (found := _on(ROLL, part)) is not None), None)
    drop = next((found for part in parts if (found := _on(DROP, part)) is not None), None)
    if roll is None or drop is None:
        return None
    return {"key": key, "item": drop["item"], "one_in": int(roll["high"]) - roll["low"] + 1}


def _conjoined(node: Node) -> list[Node]:
    """The tests an ``&&`` chain joins, each on its own."""
    if node.type == "binary_expression" and _operator(node) == "&&":
        return _conjoined(unwrapped(_field(node, "left"))) + _conjoined(unwrapped(_field(node, "right")))
    return [node]


def _operator(node: Node) -> str:
    return _field(node, "operator").type


def _field(node: Node, name: str) -> Node:
    found = node.child_by_field_name(name)
    if found is None:
        raise FactNotFound(f"`{node.type}` has no {name}")
    return found


class StarSignDropsRecord(Model):
    """The ``star_sign_drops`` record."""

    #: Each candy roll: its key, the claim's hours, each candy and the roll it is below.
    candy: list[dict[str, object]]
    #: Each item drop: its key, the item, one time in how many kills.
    items: list[dict[str, object]]


#: The drops a star sign's bonus rolls for.
STAR_SIGN_DROPS = Fact(
    name="star_sign_drops",
    at=WHOLE_FILE,
    about="the drops a star sign's bonus rolls for: Time Candy on an AFK claim, an item on a kill",
    read=read_star_sign_drops,
    gives=StarSignDropsRecord,
)
