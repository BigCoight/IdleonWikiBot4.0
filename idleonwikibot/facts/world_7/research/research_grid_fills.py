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
square by that square's level: ``legend_talents``; and the Legend Talents
listed in ``menagerie_legend_talents`` by ``levels`` with the Menagerie
unlock ``unlock``.

The grid is ``width`` squares wide: ``Grid_CanWeSelect`` finds a square's
neighbours at ``t % width`` and ``t - width``, and clamps to the last square,
``size - 1``.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, Record
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.facts.shapes.anchors import Literal, Name
from idleonwikibot.facts.shapes.composite import Strings
from idleonwikibot.facts.shapes.holes import HoleType, Int, Named, Number, Text, Words
from idleonwikibot.facts.shapes.pieces import Each, Pieces, Same
from idleonwikibot.facts.shapes.values import dug, entries, whole
from idleonwikibot.facts.shapes.variants import Variants
from idleonwikibot.models.world_7.research.research_grid_fills import ResearchGridFills
from idleonwikibot.repos._core.places import Place

#: The squares a grid has room for, as a hole's range.
SQUARES = Int()


def _record(holes: dict[str, Json]) -> Record:
    """``{"dollar_scales", "legend_talents", "arctis", "width", "size"}``."""
    talents = entries(holes, "talents") + (entries(holes, "last_talents") if "last_talents" in holes else [])
    raising = entries(holes, "raising") + (entries(holes, "last_raising") if "last_raising" in holes else [])
    return {
        "dollar_scales": {
            str(square): whole(scale)
            for square, scale in zip(entries(holes, "scaled"), entries(holes, "scale"), strict=True)
        },
        "legend_talents": {
            str(square): [int(dug(one, str)) for one in entries(listed)]
            for listed, square in zip(talents, raising, strict=True)
        },
        "arctis": {
            "square": holes["square"],
            "companion": holes["companion"],
            "owned": dug(holes, str, "owned").replace("_", " "),
            "other": dug(holes, str, "other").replace("_", " "),
            "all_bonus": holes["all_bonus"],
        },
        "menagerie_legend_talents": {
            "unlock": holes["menagerie_unlock"],
            "levels": holes["menagerie_levels"],
            "talents": [int(dug(one, str)) for one in entries(holes, "menagerie_talents")],
        } if "menagerie_unlock" in holes else None,
        "width": holes["width"],
        "size": dug(holes, int, "last") + 1,
    }


#: The grid's screen and ResearchStuff read the squares' list; the Legend
#: Talents' Max LV is its own rule.
ANCHOR = (Name("ResGridSquares"), Literal("LegendTalent_MaxLV"))
DOLLARS = Each("$at == $scaled ? Research[0][$at] * $scale : $_")
ARCTIS = (
    Same(
        "this._GenINFO[1] == $square && (Companions($companion) == 1"
        ' ? $_ = $_.replace($_, "<", $owned) : $_ = $_.replace($_, "<", $other))'
    ),
    Same("min(1, Companions($companion) * Research[0][$square]) * $all_bonus"),
    Same("$cell % $width != 0 && Research[0][max(0, min($last, round($cell - 1)))] >= 1 && $_"),
)
HOLES: dict[str, HoleType] = {
    "at": Named(),
    "scaled": SQUARES,
    "scale": Number(),
    "talents": Strings(),
    "raising": SQUARES,
    "square": SQUARES,
    "companion": Int(),
    "owned": Text(),
    "other": Text(),
    "all_bonus": Int(),
    "cell": Named(),
    "width": Int(),
    "last": SQUARES,
}

RESEARCH_GRID_FILLS = Fact(
    name="research_grid_fills",
    at=WHOLE_FILE,
    about="what Research's grid squares are filled with",
    read=Variants((
        # Each Legend Talent arm assigns, the last with no else, and the
        # Menagerie raises nine more (1.23 on).
        Pieces(
            anchor=ANCHOR,
            pieces=(
                DOLLARS,
                Each('$_.contains($talents, "" + $_) ? $_ = floor(ResearchStuff("Grid_Bonus", $raising, 1) + $_) : $_'),
                Each('$_.contains($last_talents, "" + $_) && $_ = floor(ResearchStuff("Grid_Bonus", $last_raising, 1) + $_)'),
                Same(
                    '$_.contains($menagerie_talents.split(" "), "" + $_)'
                    ' && MenagerieStuff("UnlockOwned", $menagerie_unlock, 0) == 1'
                    " && $_ = floor($menagerie_levels + $_)"
                ),
                *ARCTIS,
            ),
            holes={
                **HOLES,
                "last_talents": Strings(),
                "last_raising": SQUARES,
                "menagerie_talents": Words(),
                "menagerie_unlock": Int(),
                "menagerie_levels": Int(),
            },
            record=_record,
        ),
        # Each Legend Talent arm gives the raised level.
        Pieces(
            anchor=ANCHOR,
            pieces=(
                DOLLARS,
                Each('$_.contains($talents, "" + $_) ? floor(ResearchStuff("Grid_Bonus", $raising, 1) + $_) : $_'),
                *ARCTIS,
            ),
            holes=HOLES,
            record=_record,
        ),
    )),
    gives=ResearchGridFills,
    place=Place("Research"),
)
