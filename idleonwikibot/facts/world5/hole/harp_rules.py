"""How the Harp's strings make notes and find opals, from ``Holes("HarpNoteProduced")`` and ``Holes("HarpOpalOdds")``.

    "HarpNoteProduced" == e  return ... / Math.pow(4, t)
    "HarpOpalOdds" == e  return Math.min(1, ... * (1 - Math.pow(1 - Math.pow(.2, Holes[7][5] + 1), ...)))

The note strings ``t`` = 0, 1, 2 (strings 0, 3 and 5 on the screen) each make ``1 / divisor^t`` of the
first's notes; the opal string's chance shrinks by ``opal_base`` with each opal found (``Holes[7][5]``).
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, OneRow
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.holes import Chance, Int
from idleonwikibot.facts.shapes.pieces import Pieces
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place


class HarpRulesRecord(Model):
    """The ``harp_rules`` record."""

    #: Each later note string makes ``1 / divisor`` of the one before.
    divisor: int
    #: The opal string's chance falls as ``opal_base ^ (opals found + 1)``.
    opal_base: float


HARP_RULES = Fact(
    name="harp_rules",
    at=WHOLE_FILE,
    about="how the Harp's note strings share their notes and how its opal chance falls",
    read=Pieces(
        anchor=Literal("HarpOpalOdds"),
        pieces=("$_ / pow($divisor, $_)", "pow($opal_base, Holes[$_][$_] + 1)"),
        holes={"divisor": Int(2, 100), "opal_base": Chance()},
    ),
    gives=HarpRulesRecord,
    publish=OneRow("harp", place=Place("The Caverns", "The Harp")),
)
