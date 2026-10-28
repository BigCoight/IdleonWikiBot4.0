"""The alchemy cauldrons' names, as the cauldron screen draws them.

``AlchemyDescription`` is groups of bubble rows and names none of them. The screen
that draws a cauldron's tab writes its name in a chain on the tab shown::

    -1 == this._GenINFO[72] ? (this._DummyText = "CAULDRONS", ...) : 0 == this._GenINFO[72] ? (this._DummyText = "POWER_CAULDRON", ...) : ...

Each branch past ``-1`` (the screen's own title) is a group of the section, by its
number. The groups past the cauldrons (the vials, the Liquid Shop) are drawn on
other screens and named nowhere in the code.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, Record
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.branches import Branches, PerBranch
from idleonwikibot.facts.shapes.holes import Text
from idleonwikibot.facts.shapes.pieces import Pieces
from idleonwikibot.facts.shapes.values import table
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place

#: What the screen writes over its tabs: the anchor, and the key of the title rather than a group.
TITLE = "CAULDRONS"


def _record(read: Branches) -> Record:
    return {"names": {key: table(one)["name"] for key, one in read.keys.items() if table(one)["name"] != TITLE}}


class CauldronNamesRecord(Model):
    """The ``cauldron_names`` record: each cauldron's name as the game writes it, by its group."""

    names: dict[str, str]


CAULDRON_NAMES = Fact(
    name="cauldron_names",
    at=WHOLE_FILE,
    about="the alchemy cauldrons' names, as the cauldron screen draws each tab",
    read=PerBranch(
        anchor=Literal(TITLE),
        arm=Pieces(("this._DummyText = $name, $_",), holes={"name": Text()}),
        record=_record,
    ),
    gives=CauldronNamesRecord,
    place=Place("Alchemy"),
)
