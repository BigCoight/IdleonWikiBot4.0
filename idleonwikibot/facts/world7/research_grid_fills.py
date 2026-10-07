"""What Research's grid squares are filled with, as ``_customBlock_ResearchStuff`` computes them.

The grid screen draws a square's text with ``{`` its bonus (its value per level
times its level, times multipliers read from a save), ``}`` one plus that in
hundredths, ``|`` its level, and ``$`` ``Grid_Bonus(square, 2)``::

    2==i ? 31==t ? 25*Research[0][t] : 67==t||... ? bonus*crowns : ... : bonus

so a square listed in ``dollar_scales`` fills ``$`` with that number times its
level, and every other square's ``$`` (and its ``^`` and ``&``) follows a
count from a save. One square fills ``<`` with one of two sentences, by whether
a companion is owned; owning it with the square levelled also raises every
grid bonus by ``arctis.all_bonus`` percent (``Grid_Bonus_Allmulti``).

``LegendTalent_MaxLV`` raises the Max LV of the Legend Talents listed per
square by that square's level: ``legend_talents``.

The grid is ``width`` squares wide: ``Grid_CanWeSelect`` finds a square's
neighbours at ``t % width`` and ``t - width``, and clamps to the last square,
``size - 1``.
"""

from __future__ import annotations

import re
from typing import Any

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, OneRow, Record
from idleonwikibot.facts.shapes.anchors import Literal, Name
from idleonwikibot.facts.shapes.holes import Code, Int, Named, Number, Text
from idleonwikibot.facts.shapes.pieces import Each, Pieces, Same
from idleonwikibot.models.world7.research_grid_fills import ResearchGridFills

#: The squares a grid has room for, as a hole's range.
SQUARES = Int(0, 9999)


def _record(holes: dict[str, Any]) -> Record:
    """``{"dollar_scales", "legend_talents", "arctis", "width", "size"}``."""
    return {
        "dollar_scales": {
            str(square): int(scale) for square, scale in zip(holes["scaled"], holes["scale"], strict=True)
        },
        "legend_talents": {
            str(square): [int(one) for one in re.findall(r'"(\d+)"', listed)]
            for listed, square in zip(holes["talents"], holes["raising"], strict=True)
        },
        "arctis": {
            "square": holes["square"],
            "companion": holes["companion"],
            "owned": holes["owned"].replace("_", " "),
            "other": holes["other"].replace("_", " "),
            "all_bonus": holes["all_bonus"],
        },
        "width": holes["width"],
        "size": holes["last"] + 1,
    }


RESEARCH_GRID_FILLS = Fact(
    name="research_grid_fills",
    at=WHOLE_FILE,
    about="what Research's grid squares are filled with",
    read=Pieces(
        # The grid's screen and ResearchStuff read the squares' list; the
        # Legend Talents' Max LV is its own rule.
        anchor=(Name("ResGridSquares"), Literal("LegendTalent_MaxLV")),
        pieces=(
            Each("$at == $scaled ? Research[0][$at] * $scale : $_"),
            Each('$_.contains($talents, "" + $_) ? floor(ResearchStuff("Grid_Bonus", $raising, 1) + $_) : $_'),
            Same(
                "this._GenINFO[1] == $square && (Companions($companion) == 1"
                ' ? $_ = $_.replace($_, "<", $owned) : $_ = $_.replace($_, "<", $other))'
            ),
            Same("min(1, Companions($companion) * Research[0][$square]) * $all_bonus"),
            Same("$cell % $width != 0 && Research[0][max(0, min($last, round($cell - 1)))] >= 1 && $_"),
        ),
        holes={
            "at": Named(),
            "scaled": SQUARES,
            "scale": Number(1, 1e6),
            "talents": Code(),
            "raising": SQUARES,
            "square": SQUARES,
            "companion": Int(0, 9999),
            "owned": Text(),
            "other": Text(),
            "all_bonus": Int(1, 1000),
            "cell": Named(),
            "width": Int(2, 1000),
            "last": SQUARES,
        },
        record=_record,
    ),
    gives=ResearchGridFills,
    publish=OneRow("grid", category="Worlds/7"),
)
