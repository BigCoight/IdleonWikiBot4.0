"""The colour the Research screen tints an observation by its level, which its drawing keeps in code.

Drawing an observation (``ResObj<n>``), the screen swaps its grey for a colour by the observation's
level ``L``::

    colours = "149,148,148;152,116,99;...;118,104,121"          one "r,g,b" a level from 0
    channel = max(0, colours[min(last, L)][c] - step * max(0, L - past))

Read here: the colours (``colours``), the level they stop at (``last``), and the fall each channel
takes a level past ``past`` (``step``). Each of the three channels must read the same fall.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, Record, exactly_one
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.holes import Int, Number, Text
from idleonwikibot.facts.shapes.pieces import Each, Pieces, Same
from idleonwikibot.facts.shapes.values import entries
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place

#: The channels of a colour: red, green, blue.
CHANNELS = 3


class ObservationColoursRecord(Model):
    """The ``observation_colours`` record: each level's ``[r, g, b]`` from 0, the level the list
    stops at, and each channel's fall a level past ``past``."""

    colours: list[list[int]]
    last: int
    step: float
    past: float


def _record(holes: dict[str, Json]) -> Record:
    """The packed colours as numbers: the one text the drawing packs (copied alike) whose every entry
    is three channels.

    Raises:
        FactNotFound: If not exactly one such text is packed.
    """
    packed = {one for one in (str(each) for each in entries(holes, "colours"))
              if all(len(entry.split(",")) == CHANNELS for entry in one.split(";"))}
    exactly_one(sorted(packed), "the packed observation colours")
    colours: list[Json] = [[int(part) for part in one.split(",")] for one in packed.pop().split(";")]
    return {"colours": colours, "last": holes["last"], "step": holes["step"], "past": holes["past"]}


OBSERVATION_COLOURS = Fact(
    name="observation_colours",
    at=WHOLE_FILE,
    about="the colour the Research screen tints an observation by its level",
    read=Pieces(
        anchor=Literal("ResObj"),
        pieces=(
            Each("this._DT1 = $colours"),
            Same("min($last, this._DN2)"),
            Same("$_ - $step * max(0, this._DN2 - $past)"),
        ),
        holes={"colours": Text(), "last": Int(), "step": Number(), "past": Number()},
        record=_record,
    ),
    gives=ObservationColoursRecord,
    place=Place("Research"),
)
