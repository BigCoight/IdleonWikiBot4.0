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

import re
from collections.abc import Iterator

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import text_of, unwrapped
from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.models.base import Model

#: The key's read, as a chance in percent.
CHANCE = re.compile(r'^\w+\.randomFloatBetween\(0,\s*100\)\s*<\s*\w+\.asNumber\(a\.engine\.getGameAttribute\("DNSM"\)'
                    r"\.h\.StarSigns\.h\.(\w+)\)$")
#: The key's read, as a switch.
SWITCH = re.compile(r'^1\s*<=\s*\w+\.asNumber\(a\.engine\.getGameAttribute\("DNSM"\)\.h\.StarSigns\.h\.(\w+)\)$')
#: The claim's length.
HOURS = re.compile(r"^([\d.]+)\s*<=\s*\w+\._AwayTime\s*/\s*3600$")
#: One candy's threshold.
BELOW = re.compile(r'^([\d.]+)\s*>\s*a\.engine\.getGameAttribute\("DummyNumber"\)$')
#: One candy picked.
PICKED = re.compile(r'^a\.engine\.gameAttributes\.h\.DummyText\s*=\s*"(Timecandy\w*)"$')
#: The kill roll.
ROLL = re.compile(r"^\d+\s*==\s*\w+\.randomInt\((\d+),\s*([\d.e]+)\)$")
#: The item the kill drops.
DROP = re.compile(r'^\w+\._customBlock_DropSomething\("(\w+)"')


def read_star_sign_drops(root: Node, source: bytes) -> Record:
    """Each candy roll (key, hours, odds) and each item drop (key, item, one in).

    Raises:
        FactNotFound: If a key's roll lacks its hours or its candies, or none is found.
    """
    candy: list[Record] = []
    items: list[Record] = []
    for node in _all(root, "binary_expression"):
        said = text_of(node, source)
        if (chance := CHANCE.match(said)) is not None:
            candy.append(_candy(chance.group(1), node, source))
        elif (switch := SWITCH.match(said)) is not None:
            found = _item(switch.group(1), node, source)
            if found is not None:
                items.append(found)
    if not candy and not items:
        raise FactNotFound("no star sign key is read as a chance")
    return {"candy": candy, "items": items}


def _all(root: Node, kind: str) -> Iterator[Node]:
    """Every node of a kind under ``root``, in document order."""
    stack = [root]
    while stack:
        node = stack.pop()
        if node.type == kind:
            yield node
        stack.extend(reversed(node.children))


def _candy(key: str, node: Node, source: bytes) -> Record:
    """The tests before the roll in its own ``&&`` chain, and the action after it."""
    tests: list[str] = []
    action: Node | None = None
    child, parent = node, node.parent
    while action is None and parent is not None and parent.type in ("binary_expression", "parenthesized_expression"):
        if parent.type == "binary_expression" and _operator(parent, source) == "&&":
            if parent.child_by_field_name("right") == child:
                tests += _conjoined(unwrapped(_field(parent, "left")), source)
            else:
                action = _field(parent, "right")
        child, parent = parent, parent.parent
    hours = next((float(m.group(1)) for t in tests if (m := HOURS.match(t))), None)
    if hours is None or action is None:
        raise FactNotFound(f"the {key} roll has no claim length or no action")
    return {"key": key, "hours": hours, "odds": _odds(key, action, source)}


def _odds(key: str, action: Node, source: bytes) -> list[dict[str, float | str | None]]:
    """The first candy chain in the action: each candy and the roll it is below; the last below none."""
    for node in _all(action, "ternary_expression"):
        if PICKED.match(text_of(unwrapped(_field(node, "consequence")), source)) is None:
            continue
        odds: list[dict[str, float | str | None]] = []
        current: Node = node
        while current.type == "ternary_expression":
            below = BELOW.match(text_of(unwrapped(_field(current, "condition")), source))
            picked = PICKED.match(text_of(unwrapped(_field(current, "consequence")), source))
            if below is None or picked is None:
                raise FactNotFound(f'a {key} candy is not `N > DummyNumber ? DummyText = "..."`')
            odds.append({"item": picked.group(1), "below": float(below.group(1))})
            current = unwrapped(_field(current, "alternative"))
        last = PICKED.match(text_of(current, source))
        if last is None:
            raise FactNotFound(f"the {key} roll's last candy is not a candy")
        odds.append({"item": last.group(1), "below": None})
        return odds
    raise FactNotFound(f"the {key} roll picks no candy")


def _item(key: str, node: Node, source: bytes) -> Record | None:
    """The roll and the drop in the switch's ``&&`` chain; ``None`` where the chain has neither."""
    top: Node = node
    while top.parent is not None and (top.parent.type == "parenthesized_expression" or (
            top.parent.type == "binary_expression" and _operator(top.parent, source) == "&&")):
        top = top.parent
    parts = _conjoined(unwrapped(top), source)
    roll = next((m for t in parts if (m := ROLL.match(t))), None)
    drop = next((m for t in parts if (m := DROP.match(t))), None)
    if roll is None or drop is None:
        return None
    return {"key": key, "item": drop.group(1), "one_in": int(float(roll.group(2))) - int(roll.group(1)) + 1}


def _conjoined(node: Node, source: bytes) -> list[str]:
    """The tests an ``&&`` chain joins, each on its own."""
    if node.type == "binary_expression" and _operator(node, source) == "&&":
        return _conjoined(unwrapped(_field(node, "left")), source) + _conjoined(unwrapped(_field(node, "right")), source)
    return [text_of(node, source)]


def _operator(node: Node, source: bytes) -> str:
    return text_of(_field(node, "operator"), source)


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
