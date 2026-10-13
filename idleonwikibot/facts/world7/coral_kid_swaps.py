"""The Coral Kid upgrades whose text the screen changes for a companion's owner.

The Coral Kid screen draws upgrade ``s``'s text, then, for one upgrade, swaps a
phrase when a companion is owned::

    0 == s && 1 == Companions(0) && (this._DT1 = y.replace(this._DT1, "linking_...", "unlocking_Ballthezar_..."))

The record: each swap's upgrade, companion, and the phrase and its
replacement as the game writes them.
"""

from __future__ import annotations

import re
from collections.abc import Iterator

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import literal, text_of
from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.core.extract.guards import guards
from idleonwikibot.models.base import Model

UPGRADE = re.compile(r"^(\d+)==s$")
OWNED = re.compile(r"^1==\w+\._customBlock_Companions\((\d+)\)$")


def read_coral_kid_swaps(root: Node, source: bytes) -> Record:
    """Each swap: the upgrade, the companion, the phrase and its replacement.

    Raises:
        FactNotFound: If no swap is found.
    """
    found: list[Record] = []
    for node in _all(root, "assignment_expression"):
        left, right = node.child_by_field_name("left"), node.child_by_field_name("right")
        if left is None or right is None or text_of(left, source) != "this._DT1" or right.type != "call_expression":
            continue
        function = right.child_by_field_name("function")
        arguments = right.child_by_field_name("arguments")
        if function is None or text_of(function, source) != "y.replace" or arguments is None:
            continue
        parts = arguments.named_children
        if len(parts) != 3 or parts[1].type != "string" or parts[2].type != "string":
            continue
        tests = [re.sub(r"\s+", "", one.text) for one in guards(node, source)]
        upgrade = next((int(m.group(1)) for t in tests if (m := UPGRADE.match(t))), None)
        companion = next((int(m.group(1)) for t in tests if (m := OWNED.match(t))), None)
        if upgrade is None or companion is None:
            continue
        found.append({"upgrade": upgrade, "companion": companion,
                      "phrase": str(literal(parts[1], source)), "replacement": str(literal(parts[2], source))})
    if not found:
        raise FactNotFound("no Coral Kid upgrade's text is swapped for a companion")
    return {"swaps": found}


def _all(root: Node, kind: str) -> Iterator[Node]:
    stack = [root]
    while stack:
        node = stack.pop()
        if node.type == kind:
            yield node
        stack.extend(reversed(node.children))


class CoralKidSwapsRecord(Model):
    """The ``coral_kid_swaps`` record."""

    swaps: list[dict[str, object]]


#: The Coral Kid upgrades whose text changes for a companion's owner.
CORAL_KID_SWAPS = Fact(
    name="coral_kid_swaps",
    at=WHOLE_FILE,
    about="the Coral Kid upgrades whose text the screen changes for a companion's owner",
    read=read_coral_kid_swaps,
    gives=CoralKidSwapsRecord,
)
