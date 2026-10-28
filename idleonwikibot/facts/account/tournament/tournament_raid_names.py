"""The tournament raids' names and difficulty labels, from the raid screen's setup.

The screen keeps both as packed lists on its actor, one entry per difficulty::

    this._GenINFO.push("Molten_Mayhem|The_Burning_Tribunal|Hellfire_and_Fury|FILLER|..."),
    this._GenINFO.push(0), this._GenINFO.push([]), this._GenINFO.push("10,9,8"),
    this._GenINFO.push("BEGINNER_RAID|VETERAN_RAID|NIGHTMARE_RAID"),

``FILLER`` pads the names list past the difficulties the screen has; it is
not a raid.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, Record
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.holes import Words
from idleonwikibot.facts.shapes.pieces import Pieces
from idleonwikibot.facts.shapes.values import dug, entries
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place

#: What pads the names list; not a raid.
FILLER = "FILLER"


def _record(holes: dict[str, Json]) -> Record:
    labels: list[Json] = [dug(one, str).replace("_", " ") for one in entries(holes, "labels")]
    names: list[Json] = [dug(one, str).replace("_", " ") for one in entries(holes, "names") if one != FILLER]
    return {"names": names[: len(labels)], "labels": labels}


class TournamentRaidNamesRecord(Model):
    """The ``tournament_raid_names`` record, one entry per difficulty, easiest first."""

    #: Each difficulty's raid name.
    names: list[str]
    #: Each difficulty's label.
    labels: list[str]


#: The tournament raids' names and difficulty labels.
TOURNAMENT_RAID_NAMES = Fact(
    name="tournament_raid_names",
    at=WHOLE_FILE,
    about="the tournament raids' names and difficulty labels",
    read=Pieces(
        anchor=Literal("T3c"),
        pieces=(
            "$$$, this._GenINFO.push($names), this._GenINFO.push(0), this._GenINFO.push([]), "
            "this._GenINFO.push($_), this._GenINFO.push($labels), $$$",
        ),
        holes={"names": Words("|", least=2), "labels": Words("|", least=2)},
        record=_record,
    ),
    gives=TournamentRaidNamesRecord,
    place=Place("Tournament"),
)
