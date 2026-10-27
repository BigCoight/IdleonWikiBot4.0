"""The Laboratory's mainframe board as its screen lays it out.

From the Lab screen's code (``scripts.ActorEvents_548``):

- **Connection ranges**, ``Labb("Dist", "Gem" | "Bonus", i)``: a few jewels and
  nodes have a fixed range (``9 == i || 19 == i ? 80 : 21 == i || ... ? 100``);
  every other is ``Math.floor(80 * (1 + ...) + ...)``, ``base`` with no bonus.
- **The ring** the screen draws when the pointer is on jewel ``ring.jewel``:
  ``e.drawCircle(x, y, radius)`` in the stroke colour and width set before it.
- **Placements**: a node's frame at ``(x - frame, y - frame)`` with its icon
  ``inset`` further in, a jewel's picture at ``(x - jewel, y - jewel)``: the
  data's x and y are the icons' centres. The background layers (``LabBGa0``,
  ``LabBGa1``) are attached at ``(0, backgroundY)``, the Prism at ``(0, prismY)``,
  both before the board's scroll.

Each part is read by a pattern on the canonical tree; a picture's slot is the
number of pushes onto the screen's picture list before it, in its setup.
"""

from __future__ import annotations

from typing import Any

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import function_body, text_of
from idleonwikibot.core.extract.facts import (
    WHOLE_FILE,
    Fact,
    FactNotFound,
    OneRow,
    Record,
)
from idleonwikibot.core.extract.rule_expressions import find_branch
from idleonwikibot.core.logic.canonical import Canon
from idleonwikibot.facts.shapes.anchors import Literal, Name, canonical_of, occurrences
from idleonwikibot.facts.shapes.holes import Int, Text
from idleonwikibot.facts.shapes.links import climb, keyed_links, read_on
from idleonwikibot.models.world_4.laboratory.lab_board import LabBoard
from idleonwikibot.repos._core.places import Place

COUNT = Int(0, 10**6)
#: The block that answers ``Labb("Dist", kind, i)``.
BLOCK = "Labb"
#: The range with no bonus: ``floor(... + base * (1 + ...) + ...)``.
BASE = "$base * (1 + $_)"
#: The ring: drawn when the pointer is on a jewel, after its colour's three parts and its width.
RING_TEST = ("$_._GenINFO[106] - CustomLists.h.LabMainBonus.length == $jewel", {"jewel": COUNT})
PART = "($_ = $part) == null && $_"
WIDTH = "$_.strokeSize = $width"
CIRCLE = "$_.drawCircle($_, $_, $radius)"
#: Where an anchor's expression is read: through arithmetic and reads, or up to the call it names.
ARITHMETIC = frozenset({
    "member_expression", "subscript_expression", "binary_expression", "parenthesized_expression", "call_expression",
    "arguments",
})
PICTURED = frozenset({"member_expression", "subscript_expression", "arguments", "call_expression"})
NODE_AT = (
    Name("LabMainBonus"), ARITHMETIC, "CustomLists.h.LabMainBonus[$_][1] - $frame + ($_ * $inset - $_._GenINFO[88])",
    {"frame": COUNT, "inset": COUNT},
)
JEWEL_AT = (
    Name("JewelDesc"), ARITHMETIC, "CustomLists.h.JewelDesc[$_][0] - $offset + (0 - $_._GenINFO[88])",
    {"offset": COUNT},
)
#: A picture attached at x 0 before the scroll: ``attachImageToActor(UI12[slot][0], actor, 0 - scroll | 0, y, 1)``.
SCROLLED = (
    Name("_UIinventory12"), PICTURED,
    "engine.attachImageToActor($_._UIinventory12[$slot][0], $_.actor, 0 - $_._GenINFO[88], $y, 1)",
    {"slot": COUNT, "y": COUNT},
)
#: The background layers: ``attachImageToActor(UI12[slot][0|1], actor, 0, y, 1)``.
LAYER = (
    Name("_UIinventory12"), PICTURED,
    "engine.attachImageToActor($_._UIinventory12[$slot][$layer], $_.actor, 0, $y, 1)",
    {"slot": COUNT, "layer": Int(0, 1), "y": COUNT},
)
LIST = "this._UIinventory12"


def _ranges(root: Node, source: bytes, kind: str) -> tuple[dict[str, int], set[int]]:
    """The slots a fixed range covers, with the range, and the base of every other."""
    body = find_branch(function_body(root, source, BLOCK), source, "Dist").body
    returned = next(
        (one for one in _returns(body, source, kind)), None,
    )
    if returned is None:
        raise FactNotFound(f'Labb("Dist", "{kind}") returns nothing')
    links, rest = keyed_links(canonical_of(returned))
    fixed = {str(int(slot)): value for value, slots in links for slot in slots}
    bases = {found["base"] for one in rest.walk() if (found := read_on(BASE, one, {"base": COUNT})) is not None}
    return fixed, bases


def _returns(body: Node, source: bytes, kind: str) -> list[Node]:
    """What ``if (t == kind) return ...`` returns, in ``body``."""
    found = []
    for statement in body.named_children if body.type == "statement_block" else [body]:
        if statement.type != "if_statement":
            continue
        condition = canonical_of(statement.child_by_field_name("condition") or statement)
        if read_on("$_ == $kind", condition, {"kind": Text(choices=(kind,))}) is None:
            continue
        then = statement.child_by_field_name("consequence")
        while then is not None and then.type == "statement_block" and len(then.named_children) == 1:
            then = then.named_children[0]
        if then is not None and then.type == "return_statement" and then.named_children:
            found.append(then.named_children[0])
    return found


def _slot(root: Node, source: bytes, picture: str) -> int:
    """The `_UIinventory12` slot a picture is pushed into: the pushes before it in its setup."""
    found = occurrences(root, source, Literal(picture))
    if not found:
        raise FactNotFound(f"the Lab screen never creates {picture}")
    at = found[0]
    setup: Node | None = at
    while setup is not None and setup.type not in ("function_expression", "function_declaration", "method_definition"):
        setup = setup.parent
    if setup is None:
        raise FactNotFound(f"{picture} is created outside a function")
    pushes = 0
    stack = [setup]
    while stack:
        node = stack.pop()
        if node.start_byte >= at.start_byte:
            continue
        if node.type == "call_expression":
            function = node.child_by_field_name("function")
            target = function.child_by_field_name("object") if function is not None else None
            named = function.child_by_field_name("property") if function is not None else None
            if target is not None and named is not None and text_of(named, source) == "push" \
                    and text_of(target, source) == LIST:
                pushes += 1
        stack.extend(node.children)
    return pushes


def _ring(root: Node, source: bytes) -> list[dict[str, Any]]:
    """Each ring drawn: its jewel, colour parts, width and radius. A ring is the
    right of an ``&&`` whose left tests the jewel, around a ``drawCircle``."""
    rings = []
    for one in occurrences(root, source, Name("drawCircle")):
        node = one.parent
        while node is not None and node.type in EXPRESSION_PARTS:
            left = node.child_by_field_name("left") if node.type == "binary_expression" else None
            right = node.child_by_field_name("right") if left is not None else None
            jewel = read_on(RING_TEST[0], canonical_of(left), RING_TEST[1]) if left is not None else None
            if jewel is not None and right is not None:
                ring = _drawn(canonical_of(right))
                if ring is not None:
                    rings.append({"jewel": jewel["jewel"], **ring})
                break
            node = node.parent
    return rings


def _drawn(drawn: Canon) -> dict[str, Any] | None:
    """The colour parts, width and radius of the ring's sequence."""
    items = list(drawn.children) if drawn.kind == "seq" else [drawn]
    parts = [found["part"] for one in items[:3] if (found := read_on(PART, one, {"part": COUNT})) is not None]
    circle = next((at for at, one in enumerate(items) if read_on(CIRCLE, one, {"radius": COUNT})), None)
    if len(parts) != 3 or circle is None:
        return None
    width = next((found["width"] for one in reversed(items[:circle])
                  if (found := read_on(WIDTH, one, {"width": COUNT})) is not None), None)
    radius = read_on(CIRCLE, items[circle], {"radius": COUNT})
    if width is None or radius is None:
        return None
    return {"blue": parts[0], "green": parts[1], "red": parts[2], "width": width, "radius": radius["radius"]}


#: The syntax a ring's test and drawing are written in, up to its statement.
EXPRESSION_PARTS = frozenset({
    "member_expression", "call_expression", "arguments", "sequence_expression", "parenthesized_expression",
    "binary_expression",
})


def _once(found: list[dict[str, Any]], what: str) -> dict[str, Any]:
    ways = {tuple(sorted(one.items())) for one in found}
    if len(ways) != 1:
        raise FactNotFound(f"the Lab screen's {what} is written {len(ways)} ways, not one")
    return dict(ways.pop())


def _values(root: Node, source: bytes, anchor: Name, through: frozenset[str], wanted: str,
            holes: dict[str, Any]) -> list[dict[str, Any]]:
    """What ``wanted`` reads in the expression around each occurrence of ``anchor``."""
    tops = {(top.start_byte, top.end_byte): top for one in occurrences(root, source, anchor)
            if (top := climb(one, through)) is not None}
    return [found for top in tops.values() for node in canonical_of(top).walk()
            if (found := read_on(wanted, node, holes)) is not None]


def read_lab_board(root: Node, source: bytes) -> Record:
    """The board's ranges, ring and placements; see the module's docstring.

    Raises:
        FactNotFound: If any part is not found once.
    """
    jewels, gem_bases = _ranges(root, source, "Gem")
    nodes, bonus_bases = _ranges(root, source, "Bonus")
    bases = gem_bases | bonus_bases
    if len(bases) != 1:
        raise FactNotFound(f"the Lab's connection ranges start from {len(bases)} bases, not one")
    ring = _once(_ring(root, source), "ring")
    placed = _once(_values(root, source, *NODE_AT), "node placement")
    background = _slot(root, source, "LabBGa0.png")
    prism_slot = _slot(root, source, "Prism.png")
    layers = {one["y"] for one in _values(root, source, *LAYER) if one["slot"] == background}
    prism = {one["y"] for one in _values(root, source, *SCROLLED) if one["slot"] == prism_slot}
    if len(layers) != 1 or len(prism) != 1:
        raise FactNotFound("the Lab background's or the Prism's placement is not written once")
    return {
        "jewelRanges": jewels,
        "nodeRanges": nodes,
        "baseRange": bases.pop(),
        "ring": {"jewel": ring["jewel"], "radius": ring["radius"], "width": ring["width"],
                 "colour": f"#{ring['red']:02x}{ring['green']:02x}{ring['blue']:02x}"},
        "nodeFrame": placed["frame"],
        "nodeInset": placed["inset"],
        "jewelOffset": _once(_values(root, source, *JEWEL_AT), "jewel placement")["offset"],
        "backgroundY": layers.pop(),
        "prismY": prism.pop(),
    }


LAB_BOARD = Fact(
    name="lab_board",
    at=WHOLE_FILE,
    about="the Laboratory mainframe board's connection ranges, ring and placements",
    read=read_lab_board,
    gives=LabBoard,
    publish=OneRow("board", place=Place("Laboratory")),
)
