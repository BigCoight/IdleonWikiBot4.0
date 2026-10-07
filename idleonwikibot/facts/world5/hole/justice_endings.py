"""What the Justice monument's judge says when a run ends.

The end-of-run screen marks the run ``NoRewards!`` when no chest was collected
(``GenINFO[136]`` all 0), then picks the line::

    Object.prototype.hasOwnProperty.call(GenINFO[143].h, "NoRewards!")
        ? GenINFO[75] = "So_uh..._I_guess_I_should've_saved_at_least_SOMETHING_for_retirement_eh?_..."
        : GenINFO[75] = "Well_that_was_stressful!_..."

The record: ``{"none": text, "chests": text}``, the game's literals as written.
"""

from __future__ import annotations

from typing import Any

from pydantic import RootModel

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, Record
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.holes import Text
from idleonwikibot.facts.shapes.pieces import Pieces


def _record(holes: dict[str, Any]) -> Record:
    return {"none": holes["none"], "chests": holes["chests"]}


class JusticeEndingsRecord(RootModel[dict[str, str]]):
    """The ``justice_endings`` record: each ending's text, by what the player kept."""


JUSTICE_ENDINGS = Fact(
    name="justice_endings",
    at=WHOLE_FILE,
    about="what the Justice monument's judge says when a run ends, with no chest and with some",
    read=Pieces(
        anchor=Literal("NoRewards!"),
        pieces=('Object.prototype.hasOwnProperty.call($_, "NoRewards!") ? $_ = $none : $_ = $chests',),
        holes={"none": Text(), "chests": Text()},
        record=_record,
    ),
    gives=JusticeEndingsRecord,
)
