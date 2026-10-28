"""The Clamworks upgrades' names, as the Clamworks screen draws them.

The names are in no list. The screen draws each upgrade's name from one
space-separated literal, split and indexed by the upgrade's position, in the
expression chain that draws the upgrade's cost::

    this._DT1 = "" + "PEARL_VALUE CLAM_COMRADES ... TRUE_SCURGE".split(" ")[Math.round(this._DRI + 9 * this._GenINFO[179])]

so the names are the literal split on its own separator, in the upgrades'
order (``Spelunky[27]``): the screen shows nine upgrades a page, the page
number in ``_GenINFO[179]``.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.holes import Int, Text
from idleonwikibot.facts.shapes.pieces import Pieces
from idleonwikibot.facts.shapes.variants import Variants
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place


class ClamworksNamesRecord(Model):
    """The ``clamworks_names`` record: the upgrades' names, in their order."""

    names: list[str]


#: The screen that draws an upgrade's cost (``Clam_Cost``) draws its name from
#: one literal split on its own separator.
CLAMWORKS_NAMES = Fact(
    name="clamworks_names",
    at=WHOLE_FILE,
    about="the Clamworks upgrades' names, as the Clamworks screen draws them",
    read=Variants((
        # Nine upgrades a page, the page in ``_GenINFO[179]`` (1.23 on).
        Pieces(
            anchor=Literal("Clam_Cost"),
            pieces=('"" + $names.split($by)[round(this._DRI + 9 * this._GenINFO[$page])]',),
            holes={
                "names": Text(split_by="by"),
                "by": Text(),
                "page": Int(),
            },
            checks=("page",),
        ),
        # One page of upgrades.
        Pieces(
            anchor=Literal("Clam_Cost"),
            pieces=('"" + $names.split($by)[this._DRI]',),
            holes={
                "names": Text(split_by="by"),
                "by": Text(),
            },
        ),
    )),
    gives=ClamworksNamesRecord,
    place=Place("The Clamworks"),
)
