"""The roll shape: what using one item draws, from the branch that tests it.

The inventory's behaviour opens an item in a branch testing its id against the
used slot, ``"Quest38" == "" + InventoryOrder[slot]``; the roll reader
(:class:`~core.extract.rolls.reader.RollReader`) reads that branch's draws as
leaves. A fact names the behaviour and the item; the slot is found, once, by the
test.
"""

from __future__ import annotations

from dataclasses import dataclass

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import (
    literal,
    matches,
    strings_equal_to,
    text_of,
    unwrapped,
)
from idleonwikibot.core.extract.facts import FactNotFound, Record
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.extract.rolls.common import (
    RANDOM_BETWEEN,
    RANDOM_FLOAT,
    RANDOM_INT,
)
from idleonwikibot.core.extract.rolls.reader import RollReader
from idleonwikibot.core.extract.rolls.tested import tested_statements
from idleonwikibot.facts.shapes.anchors import Screen, one_screen

#: The attribute holding the inventory, whose used slot an item's branch tests.
INVENTORY_ORDER = "InventoryOrder"

#: The engine's random calls, any of which makes a use a draw.
RANDOM = (RANDOM_INT, RANDOM_FLOAT, RANDOM_BETWEEN)

#: ``if ("<id>" == <slot>) {...}``: an item's branch, with what it runs.
USED = (
    "((if_statement condition: (parenthesized_expression (binary_expression"
    " left: (string (string_fragment) @item) right: (_) @slot)) consequence: (_) @then))"
)

#: ``"<id>" == <slot>``: a string tested against the code beside it.
TESTED = "((binary_expression left: (string (string_fragment) @item) right: (_) @slot))"


def used_slot(prototype: Node, source: bytes, item: str, slot_from: str = INVENTORY_ORDER) -> str:
    """The code of the slot ``item`` is tested against, read from ``slot_from``.

    Raises:
        FactNotFound: If the item is tested against other than one slot.
    """
    slots = {
        text_of(one["slot"], source) for one in matches(prototype, TESTED)
        if text_of(one["item"], source) == item and strings_equal_to(one["slot"], slot_from)
    }
    if len(slots) != 1:
        raise FactNotFound(f"{item} is tested against {len(slots)} slots of {slot_from}, wanted 1")
    return slots.pop()


@dataclass(frozen=True, eq=False)
class ItemRoll:
    """What using ``item`` draws: ``{key: item, "outcomes": [leaf, ...]}``.
    ``uses`` reads the branch in the roll reader's item-use mode. Compared and
    hashed as itself, as a reader function is.

    Raises:
        FactNotFound: If the slot is not found once, or the branch draws nothing.
    """

    screen: Screen
    item: str
    key: str = "item"
    uses: bool = False

    def __call__(self, node: Node, source: bytes) -> Record:
        prototype = one_screen(node, source, self.screen)
        slot = used_slot(prototype, source, self.item)
        leaves = RollReader(source, {slot: self.item}, uses=self.uses).leaves_of(
            tested_statements(prototype, source, slot, self.item)
        )
        if not leaves:
            raise FactNotFound(f"{self.item}'s branch draws nothing")
        return {self.key: self.item, "outcomes": [*leaves]}


@dataclass(frozen=True, eq=False)
class UsedRolls:
    """Every item the behaviour uses in place with a draw, in the code's order:
    ``{"items": [{"item", "outcomes"}]}``, read in the roll reader's item-use
    mode. Items whose id starts with one of ``skip`` and branches holding one of
    ``elsewhere`` are read by other facts. Compared and hashed as itself.

    Raises:
        FactNotFound: If no item's use draws.
    """

    screen: Screen
    skip: tuple[str, ...] = ()
    elsewhere: tuple[str, ...] = ()

    def __call__(self, node: Node, source: bytes) -> Record:
        prototype = one_screen(node, source, self.screen)
        found: list[Json] = []
        seen: set[str] = set()
        for one in matches(prototype, USED):
            item, then = text_of(one["item"], source), one["then"]
            if not strings_equal_to(one["slot"], INVENTORY_ORDER) or item in seen or item.startswith(self.skip)                     or any(mark in text_of(then, source) for mark in self.elsewhere):
                continue
            seen.add(item)
            if not _rolls(then, source):
                continue
            outcomes = RollReader(source, uses=True).leaves(then)
            if any(_drawn(leaf) for leaf in outcomes):
                found.append({"item": item, "outcomes": [*outcomes]})
        if not found:
            raise FactNotFound(f"{self.screen} uses no item with a draw")
        return {"items": found}


@dataclass(frozen=True, eq=False)
class LoopedRolls:
    """Every item starting with ``prefix`` the behaviour opens in a loop, by id:
    ``{into: [{key, "passes", "outcomes"}]}``, ``passes`` the loop's count and
    ``outcomes`` one pass's draws. An item opened without a loop is read by
    another fact. Compared and hashed as itself.

    Raises:
        FactNotFound: If no such item draws in a loop.
    """

    screen: Screen
    prefix: str
    into: str
    key: str

    def __call__(self, node: Node, source: bytes) -> Record:
        prototype = one_screen(node, source, self.screen)
        slots: dict[str, str] = {}
        for one in matches(prototype, TESTED):
            item = text_of(one["item"], source)
            if item.startswith(self.prefix) and strings_equal_to(one["slot"], INVENTORY_ORDER):
                slots.setdefault(item, text_of(one["slot"], source))
        found: list[Json] = []
        for item, slot in sorted(slots.items()):
            statements = tested_statements(prototype, source, slot, item)
            loops = [one for statement in statements for one in _loops(statement)]
            if loops:
                leaves = RollReader(source, {slot: item}).leaves_of(statements)
                found.append({self.key: item, "passes": _passes(loops[0], source), "outcomes": [*leaves]})
        if not found:
            raise FactNotFound(f"no {self.prefix} in {self.screen} draws in a loop")
        return {self.into: found}


def _loops(node: Node) -> list[Node]:
    """The ``for`` loops under ``node``, outermost first."""
    found: list[Node] = []
    stack = [node]
    while stack:
        one = stack.pop(0)
        if one.type == "for_statement":
            found.append(one)
            continue
        stack.extend(one.named_children)
    return found


def _passes(loop: Node, source: bytes) -> int:
    """``n`` of the loop's ``n > i``.

    Raises:
        FactNotFound: If the loop's test is not a literal bound.
    """
    condition = loop.child_by_field_name("condition")
    if condition is not None and condition.type == "expression_statement" and condition.named_children:
        condition = condition.named_children[0]
    test = unwrapped(condition) if condition is not None else None
    if test is None or test.type != "binary_expression":
        raise FactNotFound(f"a card pack loop tests `{text_of(loop, source)[:60]}`")
    bound = unwrapped(test.named_children[0])
    count = literal(bound, source) if bound.type == "number" else None
    if not isinstance(count, int):
        raise FactNotFound(f"a card pack loop's bound is `{text_of(test, source)}`")
    return count


def _rolls(use: Node, source: bytes) -> bool:
    """Whether ``use`` draws, outside any function it defines."""
    calls = matches(
        use,
        "((call_expression function: (member_expression property: (property_identifier) @f))"
        ' (#any-of? @f "' + '" "'.join(RANDOM) + '"))',
    )
    return bool(calls)


def _drawn(outcome: dict[str, Json]) -> bool:
    """Whether an outcome turns on a draw."""
    randoms = (outcome["item"], outcome["quantity"], outcome.get("times"))
    return bool(outcome["ranges"] or outcome["picks"]) or any(
        isinstance(one, dict)
        and ("random" in one or "family" in one or "random" in str(one.get("computed", "")))
        for one in randoms
    )


