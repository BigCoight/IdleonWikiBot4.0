"""The Gaming snail's rank names, read from the list the gaming screen builds.

The names are one comma-separated string the gaming screen's behaviour pushes
onto its own ``_GenINFO`` when it starts, and read back where it draws the
snail::

    ("" + this._GenINFO[132]).split(",")[GamingSprout[32][1]] + ("_Snail_-_Lv." + level)

**The index is proved, not assumed.** ``_GenINFO`` is every actor's scratch
list; ``[132]`` names nothing until the push that fills it is found. The
index is the drawing's, and the push is counted in the behaviour holding it
(:class:`~facts.shapes.scratch.Pushed`).
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.pieces import Pieces
from idleonwikibot.facts.shapes.scratch import Pushed
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place


class SnailRanksRecord(Model):
    """The ``snail_ranks`` record."""

    index: int
    names: list[str]


SNAIL_RANKS = Fact(
    name="snail_ranks",
    at=WHOLE_FILE,
    about="the Gaming snail's name at each level",
    read=Pieces(
        anchor=Literal("_Snail_-_Lv."),
        pieces=('("" + this._GenINFO[$names]).split(",")[$_] + ("_Snail_-_Lv." + $$$)',),
        holes={"names": Pushed(split=",", index="index")},
    ),
    gives=SnailRanksRecord,
    place=Place("Gaming"),
)
