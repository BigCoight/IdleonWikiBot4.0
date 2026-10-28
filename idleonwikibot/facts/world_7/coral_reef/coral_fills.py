"""What the Coral Reef screen fills each coral's description marks with.

The screen reads a coral's text and replaces its marks for some corals only,
each guarded by the coral's index::

    this._DT1 = "" + h.string(CustomLists.CoralReef[s][0]),
    0 == s && (this._DT1 = y.replace(this._DT1, "{", "" + Math.round(Thingies("GrindTimeDaily", 0, 0)))),
    4 == s && (this._DT1 = y.replace(y.replace(this._DT1, "}", ...), "{", "" + 3 * Spelunk[13][4]))

so the record is each guarded coral's marks, each with the expression the
screen puts there, as the bundle writes it without the leading ``"" +``. Read
by the fills shape (:mod:`facts.shapes.fills`). ``Spelunk[13][i]`` is coral
``i``'s level.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, Record
from idleonwikibot.facts.shapes.anchors import Name
from idleonwikibot.facts.shapes.fills import Filled, Fills
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place

#: A text joined onto nothing: the screen's way of making a number a string.
JOINED = '""+'


def _record(filled: Filled) -> Record:
    """``{"fills": {"<coral index>": {"<mark>": "<expression>"}}}``."""
    return {
        "fills": {
            coral: {mark: value.removeprefix(JOINED) for mark, value in marks.items()}
            for coral, marks in filled.items()
        }
    }


class CoralFillsRecord(Model):
    """The ``coral_fills`` record."""

    fills: dict[str, dict[str, str]]


#: The screen's fills follow its read of the coral's description.
CORAL_FILLS = Fact(
    name="coral_fills",
    at=WHOLE_FILE,
    about="what the Coral Reef screen fills each coral's description marks with",
    read=Fills(
        anchor=Name("CoralReef"),
        start="CustomLists.h.CoralReef[$coral][0]",
        marks=("{", "}", "$"),
        record=_record,
    ),
    gives=CoralFillsRecord,
    place=Place("Coral Reef"),
)
