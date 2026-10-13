"""The talents whose most levels the game sets outside a book: a merit, a dream cloud, an Upgrade Vault upgrade.

The game keeps each talent's most levels in ``SkillLevelsMAX``, by the
talent's number, and a book raises it. Three other places set it:

- **A merit shop purchase** (``_customEvent_TaskShopPurchase``): under the
  shop's test (``N == this._GenINFO[2]``, shop ``N``) and the row's
  (``3 == this._TriggerNUM``), ``SkillLevelsMAX[T] = per * (Tasks[2][shop][row] + 1)``:
  each purchase raises talent ``T`` by ``per``.
- **A dream cloud** (``-1 == WeeklyBoss.h.d_C && (SkillLevelsMAX[T] = L)``):
  completing cloud ``C + 1`` sets talent ``T`` to ``L``.
- **An Upgrade Vault upgrade** (``SkillLevelsMAX[T] = Summoning("VaultUpgBonus", U, 0)``):
  talent ``T`` is upgrade ``U``'s bonus.

Any other assignment (a talent raised by others, by a bubble) is not one of
these routes and is left to the readers of those rules.
"""

from __future__ import annotations

import re

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import (
    literal,
    strings_equal_to,
    text_of,
    unwrapped,
)
from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.models.base import Model

#: The attribute holding each talent's most levels.
MAX = "SkillLevelsMAX"

SHOP = re.compile(r"^(\d+)\s*==\s*this\._GenINFO\[2\]$")
ROW = re.compile(r"^(\d+)\s*==\s*this\._TriggerNUM$")
CLOUD = re.compile(r'WeeklyBoss"\)\.h\.d_(\d+)')
MERIT = re.compile(r'^(\d+)\s*\*\s*\(\s*c\.asNumber\(a\.engine\.getGameAttribute\("Tasks"\)\[2\]')
VAULT = re.compile(r'^\w+\._customBlock_Summoning\("VaultUpgBonus",\s*(\d+),\s*0\)$')


def read_talent_max_routes(root: Node, source: bytes) -> Record:
    """Each route: its kind, the talent's number, and what the route says of it.

    Raises:
        FactNotFound: If no assignment of a talent's most levels is found, or a
            route's test is not where it should be.
    """
    routes: list[dict[str, int | str]] = []
    # In the code's order, so a build's record does not depend on the query's.
    for string in sorted(strings_equal_to(root, MAX), key=lambda node: node.start_byte):
        assignment = _assignment(string, source)
        if assignment is None:
            continue
        target, value = assignment
        talent = int(literal(_field(target, "index"), source))
        said = text_of(value, source)
        tests = _tests(target, source)
        if found := MERIT.match(said):
            shops = [int(m.group(1)) for t in tests if (m := SHOP.match(t))]
            rows = [int(m.group(1)) for t in tests if (m := ROW.match(t))]
            if not shops or not rows:
                raise FactNotFound(f"the merit raising talent {talent} sits under no shop and row test")
            routes.append({"kind": "merit", "talent": talent, "shop": shops[0], "row": rows[0],
                           "per": int(found.group(1))})
        elif found := VAULT.match(said):
            routes.append({"kind": "vault", "talent": talent, "upgrade": int(found.group(1))})
        elif value.type == "number":
            clouds = [int(m.group(1)) for t in tests if (m := CLOUD.search(t))]
            if clouds:
                routes.append({"kind": "dream", "talent": talent, "cloud": clouds[0] + 1,
                               "level": int(literal(value, source))})
    if not routes:
        raise FactNotFound(f"no {MAX} assignment is a merit, a dream cloud or an Upgrade Vault upgrade")
    return {"routes": routes}


def _assignment(string: Node, source: bytes) -> tuple[Node, Node] | None:
    """``SkillLevelsMAX[<number>] = value``, where the string is the attribute's name."""
    call = string.parent.parent if string.parent is not None else None
    subscript = call.parent if call is not None else None
    if subscript is None or subscript.type != "subscript_expression":
        return None
    index = subscript.child_by_field_name("index")
    assignment = subscript.parent
    if (index is None or index.type != "number" or assignment is None
            or assignment.type != "assignment_expression" or assignment.child_by_field_name("left") != subscript):
        return None
    return subscript, unwrapped(_field(assignment, "right"))


def _tests(node: Node, source: bytes) -> list[str]:
    """The tests that guard a node, innermost first: if conditions and the left of an ``&&``."""
    out: list[str] = []
    child, parent = node, node.parent
    while parent is not None:
        # An if's condition guards its own branch only, never its else.
        if parent.type == "if_statement" and parent.child_by_field_name("consequence") == child:
            out += _conjoined(unwrapped(_field(parent, "condition")), source)
        elif (parent.type == "binary_expression" and text_of(_field(parent, "operator"), source) == "&&"
              and parent.child_by_field_name("right") == child):
            out += _conjoined(unwrapped(_field(parent, "left")), source)
        child, parent = parent, parent.parent
    return out


def _conjoined(node: Node, source: bytes) -> list[str]:
    """The tests an ``&&`` chain joins, each on its own (one test where there is no ``&&``)."""
    if node.type == "binary_expression" and text_of(_field(node, "operator"), source) == "&&":
        return _conjoined(unwrapped(_field(node, "left")), source) + _conjoined(unwrapped(_field(node, "right")), source)
    return [text_of(node, source)]


def _field(node: Node, name: str) -> Node:
    found = node.child_by_field_name(name)
    if found is None:
        raise FactNotFound(f"`{node.type}` has no {name}")
    return found


class TalentMaxRoutesRecord(Model):
    """The ``talent_max_routes`` record: each route, in the code's order."""

    routes: list[dict[str, int | str]]


#: The talents whose most levels a merit, a dream cloud or an Upgrade Vault upgrade sets.
TALENT_MAX_ROUTES = Fact(
    name="talent_max_routes",
    at=WHOLE_FILE,
    about="the talents whose most levels a merit, a dream cloud or an Upgrade Vault upgrade sets",
    read=read_talent_max_routes,
    gives=TalentMaxRoutesRecord,
)
