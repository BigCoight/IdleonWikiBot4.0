"""Which chips and jewel the Laboratory's Chip Repository sells each week.

The Laboratory screen rolls its three slots when it opens::

    DN1 = floor(TimeAway.GlobalTime / 604800)
    makeRandom(round(DN1));        push(floor(getRandom() * 1000) mod (ChipDesc.length - 10))
    makeRandom(round(DN1 + 500));  push(... mod ChipDesc.length)
    makeRandom(round(DN1 + 1000)); push(... mod JewelDesc.length)
    ... a roll equal to the week before's is drawn again from
    makeRandom(round(DN5 * 500 + (1 + i) * 765 + DN1)), for i under 100
    ... then (21 <= x <= 23 || 18 <= x <= 20 && EmporiumBonus(37) != 1) && (x = max(1, x - 10))

anchored on the server variable ``ChipRepo`` the same code reads.
"""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, OneRow, Record
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.holes import Int
from idleonwikibot.facts.shapes.pieces import Each, Pieces, Same
from idleonwikibot.models.world_4.laboratory.lab_rotation import LabRotation
from idleonwikibot.repos._core.places import Place

SLOT = "this._GenINFO[102][i]"


def _record(holes: dict[str, Any]) -> Record:
    """The holes as the row: chip 1's first roll adds no seed."""
    return {
        "weekSeconds": holes["week"], "rollScale": holes["scale"], "slotSeeds": [0, *holes["seed"]],
        "chipOneShort": holes["short"], "slotStep": holes["step"], "rerollStep": holes["reroll"],
        "rerollAttempts": holes["attempts"], "alwaysFrom": holes["alwaysFrom"], "alwaysTo": holes["alwaysTo"],
        "blingFrom": holes["blingFrom"], "blingTo": holes["blingTo"], "bling": holes["bling"],
        "swapBy": holes["swapBy"], "swapLeast": holes["least"],
    }


LAB_ROTATION = Fact(
    name="lab_rotation",
    at=WHOLE_FILE,
    about="which chips and jewel the Chip Repository sells each week",
    read=Pieces(
        anchor=Literal("ChipRepo"),
        pieces=(
            "this._DN1 = floor(TimeAway.h.GlobalTime / $week)",
            Same("floor(engine.getRandom() * $scale)"),
            "round(this._DN2 - (CustomLists.h.ChipDesc.length - $short)"
            " * floor(this._DN2 / (CustomLists.h.ChipDesc.length - $short)))",
            Each("engine.makeRandom(round(this._DN1 + $seed))"),
            "for (i = 0; $attempts > i; ) {"
            " if (engine.makeRandom(round(this._DN5 * $step + (1 + i++) * $reroll + this._DN1)), $$$) { $$$ } }",
            f"({SLOT} >= $alwaysFrom && $alwaysTo >= {SLOT} || {SLOT} >= $blingFrom && $blingTo >= {SLOT}"
            f" && Ninja(\"EmporiumBonus\", $bling, 0) != 1) && ({SLOT} = max($least, {SLOT} - $swapBy))",
        ),
        holes={
            "week": Int(1, 10_000_000), "scale": Int(2, 1_000_000), "short": Int(0, 100), "seed": Int(1, 100_000),
            "attempts": Int(1, 10_000), "step": Int(1, 100_000), "reroll": Int(1, 100_000),
            "alwaysFrom": Int(0, 999), "alwaysTo": Int(0, 999), "blingFrom": Int(0, 999), "blingTo": Int(0, 999),
            "bling": Int(0, 999), "least": Int(0, 999), "swapBy": Int(1, 999),
        },
        record=_record,
    ),
    gives=LabRotation,
    publish=OneRow("lab_rotation", place=Place("Laboratory")),
)
