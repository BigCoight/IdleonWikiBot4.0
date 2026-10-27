"""What an item hands out when used, where its use rolls: the Gem Envelope, the Skeleton Key.

The inventory's handler (``scripts.ActorEvents_38``) tests the used slot's item
(``"Quest71"==""+h.string(InventoryOrder[slot])``) and runs its use. An event box
sets a trigger and calls an open function, and is read by
:mod:`facts.misc.event_boxes`; **an item whose use rolls in place** is read
here, by the roll reader in its item-use mode (:class:`~core.extract.rolls.RollReader`,
``uses=True``): each outcome is an item and quantity, or an account slot and
what it adds, with how many times a loop hands it out.

**A use is a roll when an outcome turns on a draw**: a draw range, a random
pick, or a random item, quantity or count. A use that draws only for something
else -- where a dialogue box stands -- hands out the same thing every time and
is left out, as is a card pack, which :mod:`facts.misc.card_packs` reads.
"""

from __future__ import annotations

from typing import Any

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import (
    behaviour_prototype,
    matches,
    strings_equal_to,
    text_of,
)
from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.core.extract.rolls.common import (
    RANDOM_BETWEEN,
    RANDOM_FLOAT,
    RANDOM_INT,
)
from idleonwikibot.core.extract.rolls.reader import RollReader
from idleonwikibot.facts.misc.card_packs import PACK
from idleonwikibot.facts.misc.event_boxes import INVENTORY, INVENTORY_ORDER, TRIGGER
from idleonwikibot.facts.roll_leaf import RollLeaf
from idleonwikibot.models._core.base import Model

#: The engine's random calls, any of which makes a use a roll.
RANDOM = (RANDOM_INT, RANDOM_FLOAT, RANDOM_BETWEEN)


def read_item_uses(root: Node, source: bytes) -> Record:
    """Every item the inventory uses in place with a roll, and its outcomes.

    Raises:
        FactNotFound: If the inventory's handler tests no item that rolls.
    """
    prototype = behaviour_prototype(root, source, INVENTORY)
    found: list[dict[str, Any]] = []
    seen: set[str] = set()
    for item, then in _uses(prototype, source):
        if item in seen or item.startswith(PACK) or TRIGGER.split(".")[-1] in text_of(then, source):
            continue
        seen.add(item)
        if not _rolls(then, source):
            continue
        outcomes = RollReader(source, uses=True).leaves(then)
        if any(_drawn(one) for one in outcomes):
            found.append({"item": item, "outcomes": outcomes})
    if not found:
        raise FactNotFound(f"{INVENTORY} uses no item with a roll")
    return {"items": found}


def _uses(prototype: Node, source: bytes) -> list[tuple[str, Node]]:
    """Each ``(item, use)`` the handler's ``if`` chain tests the used slot for."""
    dispatches = matches(
        prototype,
        "((if_statement condition: (parenthesized_expression (binary_expression"
        " left: (string (string_fragment) @item) right: (_) @slot)) consequence: (_) @then))",
    )
    return [
        (text_of(one["item"], source), one["then"])
        for one in dispatches
        if strings_equal_to(one["slot"], INVENTORY_ORDER)
    ]


def _rolls(use: Node, source: bytes) -> bool:
    """Whether ``use`` draws, outside any function it defines."""
    calls = matches(
        use,
        "((call_expression function: (member_expression property: (property_identifier) @f))"
        ' (#any-of? @f "' + '" "'.join(RANDOM) + '"))',
    )
    return bool(calls)


def _drawn(outcome: dict[str, Any]) -> bool:
    """Whether an outcome turns on a draw."""
    randoms = (outcome["item"], outcome["quantity"], outcome.get("times"))
    return bool(outcome["ranges"] or outcome["picks"]) or any(
        isinstance(one, dict)
        and ("random" in one or "family" in one or "random" in str(one.get("computed", "")))
        for one in randoms
    )


class Item(Model):
    """One of ``ItemUsesRecord.items``."""

    item: str
    outcomes: list[RollLeaf]


class ItemUsesRecord(Model):
    """The ``item_uses`` record."""

    items: list[Item]


ITEM_USES = Fact(
    name="item_uses",
    at=WHOLE_FILE,
    about="what an item hands out when its use rolls, with the chance of each outcome",
    read=read_item_uses,
    gives=ItemUsesRecord,
)
