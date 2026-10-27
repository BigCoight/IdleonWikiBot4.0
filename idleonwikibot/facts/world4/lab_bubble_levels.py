"""Which bubbles the Laboratory's No Bubble Left Behind levels each day, from the code that picks them.

The day's count is held between two bounds, and each pick is the lowest bubble among the first of
each cauldron, at a least level, while it is below a ceiling::

    "NBLB_bubbleQTY" == e ? Math.min(10, Math.max(3, ...))
    DummyNumber = 15, .15 > c.randomFloat() && .5 < Atoms[2] && (DummyNumber = 30)
    2 <= CauldronInfo[cauldron][bubble] && ...
    1e4 > DummyNumber3 && (... the bubble gains levels ...)
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, OneRow
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.holes import Chance, Int, Number
from idleonwikibot.facts.shapes.pieces import Pieces
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place


class LabBubbleLevelsRecord(Model):
    """The ``lab_bubble_levels`` record."""

    #: How many bubbles a day, at least and at most.
    least_bubbles: int
    most_bubbles: int
    #: The bubbles looked at: the first ``first_bubbles`` of each cauldron, or ``wide_bubbles`` on a
    #: ``wide_chance`` roll with the atom bonus.
    first_bubbles: int
    wide_bubbles: int
    wide_chance: float
    #: The Laboratory node that does it, by its place in ``LabMainBonus``.
    node: int
    #: A bubble is picked from ``least_level`` on, and only while below ``below_level``.
    least_level: int
    below_level: float


LAB_BUBBLE_LEVELS = Fact(
    name="lab_bubble_levels",
    at=WHOLE_FILE,
    about="which bubbles No Bubble Left Behind levels each day",
    read=Pieces(
        anchor=Literal("NBLB_bubbleQTY"),
        pieces=(
            "min($most_bubbles, max($least_bubbles, $_))",
            "DummyNumber = $first_bubbles; $wide_chance > random.randomFloat() && $_ < Atoms[$_]"
            " && (DummyNumber = $wide_bubbles)",
            "$least_level <= CauldronInfo[$_][$_]",
            "$below_level > DummyNumber3 && (DummyNumber = max(1, MainframeBonus($node) - 1), $$$)",
        ),
        holes={"most_bubbles": Int(1, 100), "least_bubbles": Int(1, 100), "first_bubbles": Int(1, 100),
               "wide_bubbles": Int(1, 100), "wide_chance": Chance(), "least_level": Int(0, 100),
               "below_level": Number(1, 1e9), "node": Int(0, 999)},
    ),
    gives=LabBubbleLevelsRecord,
    publish=OneRow("bubbles", place=Place("Laboratory")),
)
