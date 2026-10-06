"""What the Justice monument's judge says when a run ends.

The end-of-run screen marks the run ``NoRewards!`` when no chest was collected
(``GenINFO[136]`` all 0), then picks the line::

    Object.prototype.hasOwnProperty.call(GenINFO[143].h, "NoRewards!")
        ? GenINFO[75] = "So_uh..._I_guess_I_should've_saved_at_least_SOMETHING_for_retirement_eh?_..."
        : GenINFO[75] = "Well_that_was_stressful!_..."

The record: ``{"none": text, "chests": text}``, the game's literals as written.
"""

from __future__ import annotations

import re

from pydantic import RootModel
from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import text_of
from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record

#: The test and the two lines it picks between.
ENDINGS = re.compile(r'"NoRewards!"\)\?\w+\._GenINFO\[75\]="([^"]*)":\w+\._GenINFO\[75\]="([^"]*)"')


def _read(code: str) -> Record:
    """The record from the bundle's text; see :func:`read_justice_endings`."""
    found = list(ENDINGS.finditer(code))
    if len(found) != 1:
        raise FactNotFound(f"the Justice monument's endings: {len(found)} matches of the known shape")
    return {"none": found[0].group(1), "chests": found[0].group(2)}


def read_justice_endings(root: Node, source: bytes) -> Record:
    """``{"none": line, "chests": line}``: no chest collected, and some.

    Raises:
        FactNotFound: If the endings are not in the shape above.
    """
    return _read(text_of(root, source))


class JusticeEndingsRecord(RootModel[dict[str, str]]):
    """The ``justice_endings`` record: each ending's text, by what the player kept."""


JUSTICE_ENDINGS = Fact(
    name="justice_endings",
    at=WHOLE_FILE,
    about="what the Justice monument's judge says when a run ends, with no chest and with some",
    read=read_justice_endings,
    gives=JusticeEndingsRecord,
)
