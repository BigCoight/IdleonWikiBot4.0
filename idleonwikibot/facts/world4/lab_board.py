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

A picture's slot is the number of pushes onto the screen's picture list
before it, in its setup.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.facts.shapes.anchors import Name, Screen
from idleonwikibot.facts.shapes.collect import Collect
from idleonwikibot.facts.shapes.composite import Entry, OneOf, Within
from idleonwikibot.facts.shapes.holes import Int
from idleonwikibot.facts.shapes.inside import Every, Items, Readings
from idleonwikibot.facts.shapes.join import InBranch, Join, Read
from idleonwikibot.facts.shapes.links import Listed
from idleonwikibot.facts.shapes.pieces import Pieces, Same
from idleonwikibot.facts.shapes.scratch import PushedAt
from idleonwikibot.facts.shapes.values import dug, entries, rows, table
from idleonwikibot.models.world_4.laboratory.lab_board import LabBoard
from idleonwikibot.repos._core.places import Place

#: The Lab screen, and its list of pictures.
SCREEN, PICTURES = Screen(named="scripts.ActorEvents_548"), "this._UIinventory12"
#: A kind's connection ranges: the fixed ones by slot, then the base of every other.
RANGES = Readings({"fixed": Listed(by_number=True), "bases": Every("$base * (1 + $_)", {"base": Int()}, flat=True, least=0)})


def _ranges(kind: str) -> Within:
    return Within(f'if ($_ == "{kind}") {{ return $ranges }} else {{ $$$ }}', {"ranges": RANGES})


def _placed(picture: str, attached: str) -> Join:
    """Where a picture the screen pushes onto its list is attached: ``{"y"}``."""
    return Join(
        {"slot": Pieces(("addImgInst($slot)",), {"slot": PushedAt(picture, PICTURES)}, anchor=SCREEN),
         "attached": Collect(attached, holes={"slot": Int(), "y": Int()}, anchor=SCREEN)},
        record=lambda parts: _attached(picture, parts),
    )


def _attached(picture: str, parts: dict[str, Json]) -> Record:
    """The one height the picture's slot is attached at.

    Raises:
        FactNotFound: If it is attached at none, or at two.
    """
    heights = {dug(one, int, "y") for one in rows(parts, "attached") if one["slot"] == table(parts, "slot")["slot"]}
    if len(heights) != 1:
        raise FactNotFound(f"{picture}'s placement is not written once")
    return {"y": heights.pop()}


def _record(parts: dict[str, Json]) -> Record:
    """The board: the ranges, the one base, the ring's colour as a hex, the placements.

    Raises:
        FactNotFound: If the ranges' bases are not one.
    """
    gem, bonus = table(parts, "ranges", "gem", "ranges"), table(parts, "ranges", "bonus", "ranges")
    bases = {dug(one, int) for one in entries(gem, "bases")} | {dug(one, int) for one in entries(bonus, "bases")}
    if len(bases) != 1:
        raise FactNotFound(f"the Lab's connection ranges have {len(bases)} bases")
    ring = table(parts, "ring")
    blue, green, red = (dug(one, int) for one in entries(ring, "colour"))
    return {
        "jewelRanges": gem["fixed"], "nodeRanges": bonus["fixed"], "baseRange": bases.pop(),
        "ring": {"jewel": ring["jewel"], "radius": ring["radius"], "width": ring["width"],
                 "colour": f"#{red:02x}{green:02x}{blue:02x}"},
        "nodeFrame": table(parts, "node")["frame"], "nodeInset": table(parts, "node")["inset"],
        "jewelOffset": table(parts, "jewel")["offset"],
        "backgroundY": table(parts, "background")["y"], "prismY": table(parts, "prism")["y"],
    }


LAB_BOARD = Fact(
    name="lab_board",
    at=WHOLE_FILE,
    about="the Laboratory mainframe board's connection ranges, ring and placements",
    read=Join(
        {
            "ranges": InBranch("Labb", "Dist", Read(Readings({"gem": _ranges("Gem"), "bonus": _ranges("Bonus")}))),
            # The ring drawn when the pointer is on a jewel: its colour's parts, width and radius.
            "ring": Collect(
                "$_._GenINFO[106] - CustomLists.h.LabMainBonus.length == $jewel"
                " && ($$$colour, $_.strokeSize = $width, $_.drawCircle($_, $_, $radius), $$$)",
                holes={"jewel": Int(), "width": Int(), "radius": Int(), "colour": Items(Entry(OneOf(
                    (("part", "($_ = $part) == null && $_", {"part": Int()}),), key=None), "part"), skip=True)},
                anchor=Name("drawCircle"), one=True,
            ),
            "node": Pieces((Same("CustomLists.h.LabMainBonus[$_][1] - $frame + ($_ * $inset - $_._GenINFO[88])"),),
                           {"frame": Int(), "inset": Int()}, anchor=Name("LabMainBonus")),
            "jewel": Pieces((Same("CustomLists.h.JewelDesc[$_][0] - $offset + (0 - $_._GenINFO[88])"),),
                            {"offset": Int()}, anchor=Name("JewelDesc")),
            # The background layers, and the Prism before the board's scroll.
            "background": _placed("LabBGa0.png", f"engine.attachImageToActor($_.{PICTURES[5:]}[$slot][$_], $_.actor, 0, $y, 1)"),
            "prism": _placed("Prism.png", f"engine.attachImageToActor($_.{PICTURES[5:]}[$slot][0], $_.actor, 0 - $_._GenINFO[88], $y, 1)"),
        },
        record=_record,
    ),
    gives=LabBoard,
    place=Place("Laboratory"),
)
