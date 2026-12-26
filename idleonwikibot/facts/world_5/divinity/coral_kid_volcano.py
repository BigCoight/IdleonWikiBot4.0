"""The volcano beside the Coral Kid, whose click picks the god linked to every character.

Its handler refuses the click while the Coral Kid's upgrade that opens it (``gate``) has no level, and
otherwise steps the picked god (``chosen``, a god's row in ``GodsInfo`` counted from 1), round the first
``gods`` of them::

    0 == OptionsListAccount[gate] ? "HEY!_That's_MY_volcano!!..." : OptionsListAccount[chosen] = max(1, min(gods, ...))
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact
from idleonwikibot.facts.shapes.anchors import Prefix
from idleonwikibot.facts.shapes.holes import Int
from idleonwikibot.facts.shapes.pieces import Pieces, Same
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place


class CoralKidVolcanoRecord(Model):
    """The ``coral_kid_volcano`` record: two places in ``OptionsListAccount`` and how many gods it steps through."""

    gate: int
    chosen: int
    gods: int


CORAL_KID_VOLCANO = Fact(
    name="coral_kid_volcano",
    at=WHOLE_FILE,
    about="the volcano that links one god to every character: what opens it and where its god is kept",
    read=Pieces(
        anchor=Prefix("HEY!_That's_MY_volcano"),
        pieces=(
            Same("OptionsListAccount[$gate] == 0"),
            Same("OptionsListAccount[$chosen] = max(1, min($gods, OptionsListAccount[$chosen]))"),
        ),
        holes={"gate": Int(), "chosen": Int(), "gods": Int()},
    ),
    gives=CoralKidVolcanoRecord,
    place=Place("Divinity"),
)
