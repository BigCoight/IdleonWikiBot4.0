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

Each test is read by a pattern on its canonical tree; the code is found from
the pushes onto the lab's bonuses and the reads of ``EmporiumBonus``.
"""

from __future__ import annotations

from typing import Any

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import unwrapped
from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.core.extract.guards import guards
from idleonwikibot.core.logic.canonical import Canon
from idleonwikibot.facts.shapes.anchors import Literal, Name, canonical_of, occurrences
from idleonwikibot.facts.shapes.holes import Code, Int
from idleonwikibot.facts.shapes.links import climb, read_on
from idleonwikibot.models.base import Model

COUNT = Int(0, 10**6)
#: An upgrade owned: ``1 == Ninja("EmporiumBonus", n, 0)``, or ``round(n + i)`` in a loop.
OWNED = ('Ninja("EmporiumBonus", $upgrade, 0) == 1', {"upgrade": COUNT})
OWNED_IN_LOOP = ('Ninja("EmporiumBonus", round($upgrade + $step), 0) == 1', {"upgrade": COUNT, "step": Code()})
NOT_OWNED = ('Ninja("EmporiumBonus", $upgrade, 0) != 1', {"upgrade": COUNT})
PUSH = ("CustomLists.h.LabMainBonus.push(CustomLists.h.NinjaInfo[$row + $step])", {"row": COUNT, "step": Code()})
LOOP = ("$bound > $_", {"bound": COUNT})
LOW = ("$low <= $read", {"low": COUNT, "read": Code()})
HIGH = ("$high >= $read", {"high": COUNT, "read": Code()})


def _on(wanted: tuple[str, dict[str, Any]], node: Node | Canon) -> dict[str, Any] | None:
    return read_on(wanted[0], node if isinstance(node, Canon) else canonical_of(node), wanted[1])


def _around(node: Node, kinds: tuple[str, ...]) -> Node | None:
    """The nearest node of one of ``kinds`` around ``node``, past brackets."""
    found = node.parent
    while found is not None and found.type not in kinds:
        found = found.parent
    return found


def read_emporium_unlocks(root: Node, source: bytes) -> Record:
    """The lab bonuses, the set values and the ranges each upgrade unlocks.

    Raises:
        FactNotFound: If none is found.
    """
    lab: list[Record] = []
    for one in occurrences(root, source, Name("NinjaInfo")):
        argument = climb(one, frozenset({"member_expression", "subscript_expression", "binary_expression"}))
        held = argument.parent
        call = held.parent if held is not None and held.type == "arguments" else None
        push = _on(PUSH, call) if call is not None else None
        if call is not None and push is not None:
            lab += _pushes(call, push["row"], push["step"], source)
    sets: list[Record] = []
    ranges: list[Record] = []
    for one in occurrences(root, source, Literal("EmporiumBonus")):
        test = _around(one, ("binary_expression",))
        if test is None:
            continue
        if (owned := _on(OWNED, test)) is not None:
            found = _set(test, owned["upgrade"])
            if found is not None:
                sets.append(found)
        elif (missing := _on(NOT_OWNED, test)) is not None:
            ranged = _range(test, missing["upgrade"])
            if ranged is not None and ranged not in ranges:
                ranges.append(ranged)
    if not lab and not sets and not ranges:
        raise FactNotFound("no Jade Emporium upgrade unlocks a lab bonus, a value or a range")
    return {"lab": lab, "sets": sets, "ranges": ranges}


def _pushes(node: Node, row: int, step: str, source: bytes) -> list[Record]:
    """Each upgrade the loop around the push tests, with the row it adds."""
    owned = next(
        (found for one in guards(node, source) if one.node is not None
         and (found := _on(OWNED_IN_LOOP, one.node)) is not None and found["step"] == step),
        None,
    )
    loop = node.parent
    while loop is not None and loop.type != "for_statement":
        loop = loop.parent
    condition = loop.child_by_field_name("condition") if loop is not None else None
    bound = _on(LOOP, condition) if condition is not None else None
    # The loop counts with its own variable (``i = t++``): only its bound is read.
    if owned is None or bound is None:
        return []
    return [{"upgrade": owned["upgrade"] + at, "row": row + at} for at in range(bound["bound"])]


def _set(test: Node, upgrade: int) -> Record | None:
    """``1 == EmporiumBonus(n) && (List[a][b] = v)``: the cell set and its value."""
    parent = test.parent
    while parent is not None and parent.type == "parenthesized_expression":
        parent = parent.parent
    if parent is None or parent.type != "binary_expression" or parent.child_by_field_name("left") not in (test, None):
        return None
    right = parent.child_by_field_name("right")
    assigned = unwrapped(right) if right is not None else None
    if assigned is None or assigned.type != "assignment_expression":
        return None
    tree = canonical_of(assigned)
    target, value = tree.children if len(tree.children) == 2 else (None, None)
    if target is None or value is None or value.kind != "num" or not isinstance(value.value, float):
        return None
    at: list[int] = []
    while target.kind == "index" and len(target.children) == 2 and target.children[1].kind == "num":
        at.insert(0, int(target.children[1].value or 0))
        target = target.children[0]
    listed = target.label if target.kind == "member" and target.children and _lists(target.children[0]) else None
    if not at or listed is None:
        return None
    return {"upgrade": upgrade, "list": listed, "at": at, "value": int(value.value)}


def _lists(node: Canon) -> bool:
    """Whether a node is the game's ``CustomLists.h``."""
    return node.kind == "member" and node.label == "h" and bool(node.children) \
        and node.children[0].kind in ("attr", "name") and node.children[0].label == "CustomLists"


def _range(node: Node, upgrade: int) -> Record | None:
    """``lo <= x && hi >= x && 1 != EmporiumBonus(n)``: the bounds tested beside the upgrade."""
    chain = node.parent
    while chain is not None and chain.type == "binary_expression" and _operator(chain) == "&&":
        parts = _conjoined(chain)
        low = next((found for part in parts if (found := _on(LOW, part)) is not None), None)
        high = next((found for part in parts if (found := _on(HIGH, part)) is not None), None)
        if low is not None and high is not None and low["read"] == high["read"]:
            return {"upgrade": upgrade, "from": low["low"], "to": high["high"]}
        chain = chain.parent
    return None


def _conjoined(node: Node) -> list[Node]:
    if node.type == "parenthesized_expression" and node.named_children:
        return _conjoined(node.named_children[-1])
    if node.type == "binary_expression" and _operator(node) == "&&":
        left, right = node.child_by_field_name("left"), node.child_by_field_name("right")
        if left is not None and right is not None:
            return _conjoined(left) + _conjoined(right)
    return [node]


def _operator(node: Node) -> str:
    found = node.child_by_field_name("operator")
    return found.type if found is not None else ""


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
