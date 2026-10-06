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
"""

from __future__ import annotations

import re
from typing import Any

from tree_sitter import Node

from idleonwikibot.core.extract.facts import (
    WHOLE_FILE,
    Fact,
    FactNotFound,
    OneRow,
    Record,
)
from idleonwikibot.models.world4.lab_board import LabBoard

NUMBER = r"\d+"
DIST = re.compile(r'"Dist"==e\)\{if\("Gem"==t\)return (.*?);if\("Bonus"==t\)return (.*?);')
#: ``9==i||19==i?80:`` -- the slots a fixed range covers, and the range.
FIXED = re.compile(r"((?:\d+==i\|\|)*\d+==i)\?(\d+):")
BASE = re.compile(r"Math\.floor\((\d+)\*\(1\+")
RING = re.compile(
    r"(\d+)==c\.asNumber\(this\._GenINFO\[106\]\)-a\.engine\.getGameAttribute\(\"CustomLists\"\)\.h\.LabMainBonus\.length&&"
    r"\(null==\(n=(\d+)\)&&\(n=0\),null==\(i=(\d+)\)&&\(i=0\),null==\(t=(\d+)\)&&\(t=0\),"
    r"e\.strokeColor=t<<16\|i<<8\|n,e\.strokeSize=(\d+),e\.drawCircle\([^,]+,[^,]+,(\d+)\)"
)
NODE_AT = re.compile(r"LabMainBonus\[0\|this\._DN10\]\[1\]\)-(\d+)\+\((\d+)\*r-c\.asNumber\(this\._GenINFO\[88\]\)\)")
JEWEL_AT = re.compile(r"JewelDesc\[0\|this\._DN10\]\[0\]\)-(\d+)\+\(0-c\.asNumber\(this\._GenINFO\[88\]\)\)")
#: A picture attached at x 0 before the scroll: ``attachImageToActor(UI12[slot][0], actor, 0 - scroll | 0, y, 1)``.
SCROLLED = re.compile(r"attachImageToActor\(this\._UIinventory12\[(\d+)\]\[0\],this\.actor,0-c\.asNumber\(this\._GenINFO\[88\]\)\|0,(\d+),1\)")
#: The background layers: ``attachImageToActor(UI12[slot][0|1], actor, 0, y, 1)``.
LAYER = re.compile(r"attachImageToActor\(this\._UIinventory12\[(\d+)\]\[[01]\],this\.actor,0,(\d+),1\)")
PUSH = "this._UIinventory12.push("


def _fixed(branch: str) -> dict[str, int]:
    return {slot: int(value) for slots, value in FIXED.findall(branch) for slot in re.findall(r"(\d+)==i", slots)}


def _slot(text: str, picture: str) -> int:
    """The `_UIinventory12` slot a picture is pushed into: the pushes before it in its setup."""
    at = text.find(f'addImgInst("{picture}")')
    if at < 0:
        raise FactNotFound(f"the Lab screen never creates {picture}")
    start = text.rfind("_customEvent", 0, at)
    return text.count(PUSH, start, at)


def _once(pattern: re.Pattern[str], text: str, what: str) -> Any:
    found = set(pattern.findall(text))
    if len(found) != 1:
        raise FactNotFound(f"the Lab screen's {what} is written {len(found)} ways, not one")
    return found.pop()


def read_lab_board(root: Node, source: bytes) -> Record:
    """The board's ranges, ring and placements; see the module's docstring.

    Raises:
        FactNotFound: If any part is not found once.
    """
    text = source.decode("utf-8", "replace")
    gem, bonus = _once(DIST, text, "connection range")
    bases = {int(one) for one in BASE.findall(gem) + BASE.findall(bonus)}
    if len(bases) != 1:
        raise FactNotFound(f"the Lab's connection ranges start from {len(bases)} bases, not one")
    jewel, blue, green, red, width, radius = _once(RING, text, "ring")
    frame, inset = _once(NODE_AT, text, "node placement")
    layers = {slot: y for slot, y in LAYER.findall(text) if int(slot) == _slot(text, "LabBGa0.png")}
    prism = {slot: y for slot, y in SCROLLED.findall(text) if int(slot) == _slot(text, "Prism.png")}
    if len(set(layers.values())) != 1 or len(set(prism.values())) != 1:
        raise FactNotFound("the Lab background's or the Prism's placement is not written once")
    return {
        "jewelRanges": _fixed(gem),
        "nodeRanges": _fixed(bonus),
        "baseRange": bases.pop(),
        "ring": {"jewel": int(jewel), "radius": int(radius), "width": int(width),
                 "colour": f"#{int(red):02x}{int(green):02x}{int(blue):02x}"},
        "nodeFrame": int(frame),
        "nodeInset": int(inset),
        "jewelOffset": int(_once(JEWEL_AT, text, "jewel placement")),
        "backgroundY": int(next(iter(layers.values()))),
        "prismY": int(next(iter(prism.values()))),
    }


LAB_BOARD = Fact(
    name="lab_board",
    at=WHOLE_FILE,
    about="the Laboratory mainframe board's connection ranges, ring and placements",
    read=read_lab_board,
    gives=LabBoard,
    publish=OneRow("board", category="Worlds/4"),
)
