"""The Rift bonuses' descriptions, from the screen that draws them.

The Rift screen draws the bonus the player has tapped, ``_GenINFO[90]``, in a
chain of branches::

    0 == this._GenINFO[90] ? this._DummyText = "The_trapper_drone_in_World_3_will_..." : 1 == this._GenINFO[90] ? ...

Each branch sets ``_DummyText`` several times: readouts of the player's own
progress (``YOU_HAVE_``, ``TOT_LV;``) and, for most bonuses, one sentence that
describes it. A bonus's description is the first text its branch sets that is
a sentence: at least ``SENTENCE`` characters with a lower-case letter. A bonus
whose branch sets none (Skill Mastery and Construct Mastery draw a table of
levels) has no description.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, Record
from idleonwikibot.facts.shapes.anchors import Prefix
from idleonwikibot.facts.shapes.branches import Branches, PerBranch
from idleonwikibot.facts.shapes.holes import FirstSentence
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place

#: How long a text must be to be a description rather than a readout.
SENTENCE = 40


def _record(read: Branches) -> Record:
    return {"descriptions": read.keys}


class RiftScreenRecord(Model):
    """The ``rift_screen`` record."""

    descriptions: dict[str, str | None]


RIFT_SCREEN = Fact(
    name="rift_screen",
    at=WHOLE_FILE,
    about="the Rift bonuses' descriptions, as the Rift screen draws them",
    read=PerBranch(
        anchor=Prefix("The_trapper_drone_in_World_3"),
        arm=FirstSentence("_DummyText", SENTENCE),
        record=_record,
    ),
    gives=RiftScreenRecord,
    place=Place("Rift"),
)
