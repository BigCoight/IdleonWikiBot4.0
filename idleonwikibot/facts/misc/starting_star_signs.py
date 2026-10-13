"""The star signs a new player starts with unlocked.

When a player has no sign unlocked (``0 == mapCount(StarSignsUnlocked)``), the
game unlocks a few: ``StarSignsUnlocked.h.The_Buff_Guy = 1, ...``. The names
are the signs' own, underscores and all.
"""

from __future__ import annotations

import re

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import strings_equal_to, text_of, unwrapped
from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.models.base import Model

#: The test that opens the run of unlocks: the player has none.
NONE_YET = re.compile(r'^0\s*==\s*\w+\.mapCount\(a\.engine\.getGameAttribute\("StarSignsUnlocked"\)\)$')

#: One unlock in the run.
UNLOCK = re.compile(r'a\.engine\.getGameAttribute\("StarSignsUnlocked"\)\.h\.(\w+)\s*=\s*1\b')


def read_starting_star_signs(root: Node, source: bytes) -> Record:
    """The signs unlocked for a player who has none, in the code's order.

    Raises:
        FactNotFound: If the run is not found once.
    """
    runs: list[list[str]] = []
    for string in strings_equal_to(root, "StarSignsUnlocked"):
        node = string
        while node.parent is not None and node.type != "expression_statement":
            node = node.parent
            if node.type != "binary_expression" or text_of(_field(node, "operator"), source) != "&&":
                continue
            if NONE_YET.match(text_of(unwrapped(_field(node, "left")), source)):
                runs.append(UNLOCK.findall(text_of(_field(node, "right"), source)))
                break
    found = {tuple(run) for run in runs if run}
    if len(found) != 1:
        raise FactNotFound(f"the starting signs are unlocked in {len(found)} different ways, not one")
    return {"signs": list(found.pop())}


def _field(node: Node, name: str) -> Node:
    found = node.child_by_field_name(name)
    if found is None:
        raise FactNotFound(f"`{node.type}` has no {name}")
    return found


class StartingStarSignsRecord(Model):
    """The ``starting_star_signs`` record: the signs' names, as the game writes them."""

    signs: list[str]


#: The star signs a new player starts with unlocked.
STARTING_STAR_SIGNS = Fact(
    name="starting_star_signs",
    at=WHOLE_FILE,
    about="the star signs a new player starts with unlocked",
    read=read_starting_star_signs,
    gives=StartingStarSignsRecord,
)
