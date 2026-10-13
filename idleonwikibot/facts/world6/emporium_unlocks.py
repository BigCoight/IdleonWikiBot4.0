"""What a Jade Emporium upgrade unlocks elsewhere: a lab bonus, a raised count, a range of jewels.

Each reads ``Ninja("EmporiumBonus", n, 0)``, upgrade ``n`` owned when it is 1:

- **Lab bonuses**: ``for (i < N) LabMainBonus.length < K + i && 1 == EmporiumBonus(B + i)
  && LabMainBonus.push(NinjaInfo[R + i])``: upgrade ``B + i`` adds row ``R + i`` of
  ``NinjaInfo`` to the lab's bonuses.
- **Set values**: ``1 == EmporiumBonus(n) && (List[a][b] = v)``: owning the
  upgrade sets a list's cell (The Edge's artifact count, ``IslandInfobox[14][2] = 4``).
- **Ranges**: ``lo <= x && hi >= x && 1 != EmporiumBonus(n)``: without the
  upgrade, the options ``lo`` to ``hi`` are passed over (the Jewel Spinner's
  jewels 18 to 20).
"""

from __future__ import annotations

import re
from collections.abc import Iterator

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import text_of
from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.core.extract.guards import guards
from idleonwikibot.models.base import Model

OWNED = re.compile(r'^1\s*==\s*\w+\._customBlock_Ninja\("EmporiumBonus",\s*(?:Math\.round\()?(\d+)(?:\s*\+\s*(\w+)\))?,\s*0\)$')
NOT_OWNED = re.compile(r'^1\s*!=\s*\w+\._customBlock_Ninja\("EmporiumBonus",\s*(\d+),\s*0\)$')
PUSH = re.compile(r'^a\.engine\.getGameAttribute\("CustomLists"\)\.h\.LabMainBonus\.push\('
                  r'a\.engine\.getGameAttribute\("CustomLists"\)\.h\.NinjaInfo\[(\d+)\s*\+\s*(\w+)\]\)$')
LOOP = re.compile(r"^(\d+)\s*>\s*(\w+)$")
CELL = re.compile(r'^a\.engine\.getGameAttribute\("CustomLists"\)\.h\.(\w+)((?:\[\d+\])+)$')
LOW = re.compile(r"^(\d+)\s*<=\s*(.+)$")
HIGH = re.compile(r"^(\d+)\s*>=\s*(.+)$")


def read_emporium_unlocks(root: Node, source: bytes) -> Record:
    """The lab bonuses, the set values and the ranges each upgrade unlocks.

    Raises:
        FactNotFound: If none is found.
    """
    lab: list[Record] = []
    sets: list[Record] = []
    ranges: list[Record] = []
    for node in _all(root, ("call_expression", "assignment_expression", "binary_expression")):
        said = _plain(text_of(node, source))
        if node.type == "call_expression" and (push := PUSH.match(said)) is not None:
            lab += _pushes(node, int(push.group(1)), push.group(2), source)
        elif node.type == "assignment_expression":
            found = _set(node, source)
            if found is not None:
                sets.append(found)
        elif node.type == "binary_expression" and (missing := NOT_OWNED.match(said)) is not None:
            found = _range(node, int(missing.group(1)), source)
            if found is not None and found not in ranges:
                ranges.append(found)
    if not lab and not sets and not ranges:
        raise FactNotFound("no Jade Emporium upgrade unlocks a lab bonus, a value or a range")
    return {"lab": lab, "sets": sets, "ranges": ranges}


def _pushes(node: Node, row: int, step: str, source: bytes) -> list[Record]:
    """Each upgrade the loop around the push tests, with the row it adds."""
    tests = [_plain(one.text) for one in guards(node, source)]
    owned = next((m for t in tests if (m := OWNED.match(t)) is not None and m.group(2) == step), None)
    loop = node.parent
    while loop is not None and loop.type != "for_statement":
        loop = loop.parent
    condition = loop.child_by_field_name("condition") if loop is not None else None
    bound = LOOP.match(_plain(text_of(condition, source)).rstrip(";").strip()) if condition is not None else None
    # The loop counts with its own variable (``i = t++``): only its bound is read.
    if owned is None or bound is None:
        return []
    return [{"upgrade": int(owned.group(1)) + at, "row": row + at} for at in range(int(bound.group(1)))]


def _set(node: Node, source: bytes) -> Record | None:
    left, right = node.child_by_field_name("left"), node.child_by_field_name("right")
    if left is None or right is None or right.type != "number":
        return None
    cell = CELL.match(_plain(text_of(left, source)))
    if cell is None:
        return None
    parent = node.parent
    while parent is not None and parent.type == "parenthesized_expression":
        parent = parent.parent
    if parent is None or parent.type != "binary_expression":
        return None
    left_test = parent.child_by_field_name("left")
    owned = OWNED.match(_plain(text_of(left_test, source))) if left_test is not None else None
    if owned is None or owned.group(2) is not None:
        return None
    at = [int(one) for one in re.findall(r"\[(\d+)\]", cell.group(2))]
    return {"upgrade": int(owned.group(1)), "list": cell.group(1), "at": at, "value": int(text_of(right, source))}


def _range(node: Node, upgrade: int, source: bytes) -> Record | None:
    """``lo <= x && hi >= x && 1 != EmporiumBonus(n)``: the bounds tested beside the upgrade."""
    chain = node.parent
    while chain is not None and chain.type == "binary_expression" and _operator(chain, source) == "&&":
        parts = [_plain(text_of(one, source)) for one in _conjoined(chain, source)]
        low = next((m for p in parts if (m := LOW.match(p)) is not None), None)
        high = next((m for p in parts if (m := HIGH.match(p)) is not None), None)
        if low is not None and high is not None and low.group(2) == high.group(2):
            return {"upgrade": upgrade, "from": int(low.group(1)), "to": int(high.group(1))}
        chain = chain.parent
    return None


def _conjoined(node: Node, source: bytes) -> list[Node]:
    if node.type == "parenthesized_expression" and node.named_children:
        return _conjoined(node.named_children[-1], source)
    if node.type == "binary_expression" and _operator(node, source) == "&&":
        left, right = node.child_by_field_name("left"), node.child_by_field_name("right")
        if left is not None and right is not None:
            return _conjoined(left, source) + _conjoined(right, source)
    return [node]


def _operator(node: Node, source: bytes) -> str:
    found = node.child_by_field_name("operator")
    return text_of(found, source) if found is not None else ""


def _plain(said: str) -> str:
    said = re.sub(r"\s+", " ", said).strip()
    said = re.sub(r"c\.asNumber\(((?:this\._GenINFO\[\d+\])(?:\[\w+\])?)\)", r"\1", said)
    while said.startswith("(") and said.endswith(")"):
        said = said[1:-1].strip()
    return said


def _all(root: Node, kinds: tuple[str, ...]) -> Iterator[Node]:
    stack = [root]
    while stack:
        node = stack.pop()
        if node.type in kinds:
            yield node
        stack.extend(reversed(node.children))


class EmporiumUnlocksRecord(Model):
    """The ``emporium_unlocks`` record."""

    #: Each upgrade and the ``NinjaInfo`` row it adds to the lab's bonuses.
    lab: list[dict[str, int]]
    #: Each upgrade, the list and cell it sets, and the value.
    sets: list[dict[str, object]]
    #: Each upgrade and the options passed over without it.
    ranges: list[dict[str, int]]


#: What a Jade Emporium upgrade unlocks elsewhere.
EMPORIUM_UNLOCKS = Fact(
    name="emporium_unlocks",
    at=WHOLE_FILE,
    about="what a Jade Emporium upgrade unlocks elsewhere: a lab bonus, a raised count, a range of jewels",
    read=read_emporium_unlocks,
    gives=EmporiumUnlocksRecord,
)
