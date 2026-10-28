"""The sign drops shape: what a star sign's key turns on when it is read as a
chance or a switch.

Each read of a key under ``read`` (``DNSM.h.StarSigns.h.TimeCandy``) is one of:

- **a chance** (``random.randomFloatBetween(0, 100) < key``): a candy roll, the
  claim's least hours tested in its own ``&&`` chain, and the first chain of
  candies picked by a draw in the action it guards;
- **a switch** (``1 <= key``): an item drop, the ``N == randomInt(low, high)``
  roll and the drop in its ``&&`` chain, ``one_in`` the roll's range.
"""

from __future__ import annotations

from dataclasses import dataclass

from tree_sitter import Node

from idleonwikibot.core.extract import nodes
from idleonwikibot.core.extract.code_literals import unwrapped
from idleonwikibot.core.extract.facts import FactNotFound, Record
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.facts.shapes.anchors import Name, occurrences, read_wanted
from idleonwikibot.facts.shapes.holes import Code, HoleType, Int, Number, Text
from idleonwikibot.facts.shapes.values import number, whole


@dataclass(frozen=True, eq=False)
class SignDrops:
    """``{"candy": [{"key", "hours", "odds"}], "items": [{"key", "item", "one_in"}]}``
    for every key ``keys`` names under ``read``. Compared and hashed as itself.

    Raises:
        FactNotFound: If a key's roll lacks its hours or its candies, or none is found.
    """

    keys: Name
    read: str

    def __call__(self, node: Node, source: bytes) -> Record:
        return _read(node, source, self.keys, self.read)


NUMBER = Number()
#: The key's read, as a chance in percent.
CHANCE: tuple[str, dict[str, HoleType]] = ("random.randomFloatBetween(0, 100) < $read", {"read": Code()})
#: The key's read, as a switch.
SWITCH: tuple[str, dict[str, HoleType]] = ("1 <= $read", {"read": Code()})
#: The claim's length.
HOURS: tuple[str, dict[str, HoleType]] = ("$hours <= $_._AwayTime / 3600", {"hours": NUMBER})
#: One candy's threshold.
BELOW: tuple[str, dict[str, HoleType]] = ("$below > DummyNumber", {"below": NUMBER})
#: One candy picked.
PICKED: tuple[str, dict[str, HoleType]] = ("DummyText = $item", {"item": Text()})
#: The kill roll.
ROLL: tuple[str, dict[str, HoleType]] = ("$_ == random.randomInt($low, $high)", {"low": Int(), "high": NUMBER})
#: The item the kill drops.
DROP: tuple[str, dict[str, HoleType]] = ("DropSomething($item, $$$)", {"item": Text()})


def _key(found: dict[str, Json] | None, read: str) -> str | None:
    """The sign key a read names, or None for another read."""
    if found is None or not str(found["read"]).startswith(read):
        return None
    key = str(found["read"]).removeprefix(read)
    return key if key.isidentifier() else None


def _candy_item(found: dict[str, Json] | None) -> str | None:
    """The candy a pick names, or None for another pick."""
    return str(found["item"]) if found is not None and str(found["item"]).startswith("Timecandy") else None


def _read(root: Node, source: bytes, keys: Name, read: str) -> Record:
    candy: list[Record] = []
    items: list[Record] = []
    seen: set[tuple[int, int]] = set()
    for one in occurrences(root, source, keys):
        node = one
        while node.parent is not None and node.type != "binary_expression":
            node = node.parent
        if node.type != "binary_expression" or (node.start_byte, node.end_byte) in seen:
            continue
        seen.add((node.start_byte, node.end_byte))
        if (key := _key(read_wanted(CHANCE, node), read)) is not None:
            candy.append(_candy(key, node, source))
        elif (key := _key(read_wanted(SWITCH, node), read)) is not None:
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
        if parent.type == "binary_expression" and nodes.operator(parent) == "&&":
            if parent.child_by_field_name("right") == child:
                tests += nodes.conjoined(unwrapped(nodes.field(parent, "left")))
            else:
                action = nodes.field(parent, "right")
        child, parent = parent, parent.parent
    hours = next((found["hours"] for test in tests if (found := read_wanted(HOURS, test)) is not None), None)
    if hours is None or action is None:
        raise FactNotFound(f"the {key} roll has no claim length or no action")
    return {"key": key, "hours": hours, "odds": _odds(key, action)}


def _odds(key: str, action: Node) -> list[Json]:
    """The first candy chain in the action: each candy and the roll it is below; the last below none."""
    for node in _all(action, "ternary_expression"):
        if _candy_item(read_wanted(PICKED, unwrapped(nodes.field(node, "consequence")))) is None:
            continue
        odds: list[Json] = []
        current: Node = node
        while current.type == "ternary_expression":
            below = read_wanted(BELOW, unwrapped(nodes.field(current, "condition")))
            picked = _candy_item(read_wanted(PICKED, unwrapped(nodes.field(current, "consequence"))))
            if below is None or picked is None:
                raise FactNotFound(f'a {key} candy is not `N > DummyNumber ? DummyText = "..."`')
            odds.append({"item": picked, "below": below["below"]})
            current = unwrapped(nodes.field(current, "alternative"))
        last = _candy_item(read_wanted(PICKED, current))
        if last is None:
            raise FactNotFound(f"the {key} roll's last candy is not a candy")
        odds.append({"item": last, "below": None})
        return odds
    raise FactNotFound(f"the {key} roll picks no candy")


def _item(key: str, node: Node, source: bytes) -> Record | None:
    """The roll and the drop in the switch's ``&&`` chain; ``None`` where the chain has neither."""
    top: Node = node
    while top.parent is not None and (top.parent.type == "parenthesized_expression" or (
            top.parent.type == "binary_expression" and nodes.operator(top.parent) == "&&")):
        top = top.parent
    parts = nodes.conjoined(unwrapped(top))
    roll = next((found for part in parts if (found := read_wanted(ROLL, part)) is not None), None)
    drop = next((found for part in parts if (found := read_wanted(DROP, part)) is not None), None)
    if roll is None or drop is None:
        return None
    return {"key": key, "item": drop["item"], "one_in": whole(roll["high"]) - number(roll["low"]) + 1}
