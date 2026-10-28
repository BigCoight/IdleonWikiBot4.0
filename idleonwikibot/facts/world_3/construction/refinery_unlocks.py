"""What each refinery salt costs to unlock, from the refinery screen's own list.

The screen's ``init`` pushes the list, after its two ``"Blank"`` slots::

    this._DummyList=[], this._DummyList.push(0), this._DummyList.push(0),
    this._DummyList.push(40), ..., this._GenINFO.push(this._DummyList)

and unlocks salt ``s`` (from 0) for ``list[s + 1]`` of the salt before it,
taken from storage. The first salt is open from the start.

The list's index is the one the screen reads a cost at, next to the salt's
name (``"Refinery" + Math.round(s + 3 * page)``): ``this._GenINFO[69][1 + ...]``;
the list is the value the screen's ``init`` pushes at that index, past its first
place (:class:`~facts.shapes.scratch.Pushed`).
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.holes import Int
from idleonwikibot.facts.shapes.pieces import Pieces, Same
from idleonwikibot.facts.shapes.scratch import Pushed
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place


class RefineryUnlocksRecord(Model):
    """The ``refinery_unlocks`` record."""

    costs: list[int]


REFINERY_UNLOCKS = Fact(
    name="refinery_unlocks",
    at=WHOLE_FILE,
    about="what each refinery salt costs to unlock, in the salt before it",
    read=Pieces(
        anchor=Literal("Refinery"),
        pieces=(
            Same('"Refinery" + round(this._GenINFO[$salt] * 3 + s)'),
            Same("this._GenINFO[$costs][this._GenINFO[$salt] * 3 + s + 1]"),
        ),
        holes={"costs": Pushed(skip=1, whole=True), "salt": Int()},
        checks=("salt",),
    ),
    gives=RefineryUnlocksRecord,
    place=Place("Construction"),
)
