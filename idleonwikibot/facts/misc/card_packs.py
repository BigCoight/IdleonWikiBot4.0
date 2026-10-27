"""What each card pack rolls, read from the code that opens it.

A card pack is opened in the inventory's handler (``scripts.ActorEvents_38``),
in a branch named by the pack's item::

    if ("CardPack1" == "" + h.string(InventoryOrder[slot])) { ...
        for (var i = 0; 3 > i;) { ... roll one card ... } }

**The shapes differ by pack** -- an ``if``, a branch two packs share and then
tell apart inside (``"CardPack5"==X || "CardPack3"==X``), a conditional -- so a
pack is read from every statement that tests its own item, with that test
known, as the event boxes are. Each pass of the loop rolls one card and its
border, so a pack is its number of passes and the outcomes of one pass, read
by the roll reader (:mod:`core.extract.rolls`). A test of the pass number (``3 != u``, a last
card that is always a boss card) is kept as a state test on the outcomes it
decides. A pack the handler opens through an event-box function is read with
the event boxes.
"""

from __future__ import annotations

from typing import Any

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import (
    behaviour_prototype,
    literal,
    matches,
    strings_equal_to,
    text_of,
    unwrapped,
)
from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.core.extract.rolls.reader import RollReader
from idleonwikibot.core.extract.rolls.tested import tested_statements
from idleonwikibot.facts.roll_leaf import RollLeaf
from idleonwikibot.models._core.base import Model

#: The inventory's behaviour, which opens the packs.
INVENTORY = "scripts.ActorEvents_38"

#: The item ids of card packs share this prefix.
PACK = "CardPack"

#: The attribute holding the inventory, whose used slot a pack branch tests.
INVENTORY_ORDER = "InventoryOrder"


def read_card_packs(root: Node, source: bytes) -> Record:
    """Every pack the handler opens in place: its passes and one pass's outcomes.

    Raises:
        FactNotFound: If no pack is tested, or a pack's code holds no loop
            whose passes are a literal count.
    """
    prototype = behaviour_prototype(root, source, INVENTORY)
    tests = matches(
        prototype,
        "((binary_expression left: (string (string_fragment) @pack) right: (_) @slot))",
    )
    packs: dict[str, str] = {}
    for test in tests:
        if text_of(test["pack"], source).startswith(PACK) and strings_equal_to(test["slot"], INVENTORY_ORDER):
            packs.setdefault(text_of(test["pack"], source), text_of(test["slot"], source))
    found: list[dict[str, Any]] = []
    for pack, slot in sorted(packs.items()):
        statements = tested_statements(prototype, source, slot, pack)
        loops = [one for statement in statements for one in _loops(statement)]
        if not loops:
            # Opened through an event-box function; read with the boxes.
            continue
        leaves = RollReader(source, {slot: pack}).leaves_of(statements)
        found.append({"pack": pack, "passes": _passes(loops[0], source), "outcomes": leaves})
    if not found:
        raise FactNotFound(f"no {PACK} in {INVENTORY} rolls in a loop")
    return {"packs": found}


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


class Pack(Model):
    """One of ``CardPacksRecord.packs``."""

    pack: str
    passes: int
    outcomes: list[RollLeaf]


class CardPacksRecord(Model):
    """The ``card_packs`` record."""

    packs: list[Pack]


CARD_PACKS = Fact(
    name="card_packs",
    at=WHOLE_FILE,
    about="what each card pack rolls per card, and how many cards it rolls",
    read=read_card_packs,
    gives=CardPacksRecord,
)
