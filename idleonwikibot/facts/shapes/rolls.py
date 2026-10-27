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

from idleonwikibot.core.extract.code_literals import matches, strings_equal_to, text_of
from idleonwikibot.core.extract.facts import FactNotFound, Record
from idleonwikibot.core.extract.rolls.reader import RollReader
from idleonwikibot.core.extract.rolls.tested import tested_statements
from idleonwikibot.facts.shapes.anchors import Screen, one_screen

#: The attribute holding the inventory, whose used slot an item's branch tests.
INVENTORY_ORDER = "InventoryOrder"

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
        return {self.key: self.item, "outcomes": leaves}
