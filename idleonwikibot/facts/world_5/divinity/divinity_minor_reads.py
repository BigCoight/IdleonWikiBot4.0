"""Where the game adds a god's minor link bonus: from every character together, or from the one playing.

Each read is ``Divinity("Bonus_Minor", <character>, <bonus index>)``; character ``-1`` is the sum over the
account's characters (``Bonus_Minor``'s first arm, :mod:`facts.world_5.divinity.divinity_link_rules`). A
bonus index read both ways refuses the fact.
"""

from __future__ import annotations

from idleonwikibot.core.extract.errors import FactNotFound
from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, Record
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.holes import Raw
from idleonwikibot.facts.shapes.pieces import Each, Pieces
from idleonwikibot.facts.shapes.values import dug, rows, whole
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place

#: The character that stands for all of the account's.
EVERY_CHARACTER = "-1"


class DivinityMinorReadsRecord(Model):
    """The ``divinity_minor_reads`` record: the bonus indices summed over the account's characters, and
    those read for the character playing."""

    account: list[int]
    character: list[int]


def _record(holes: dict[str, Json]) -> Record:
    """Each bonus index by how it is read.

    Raises:
        FactNotFound: If an index is read both ways.
    """
    found = [(dug(one, str, "who"), whole(one, "bonus")) for one in rows(holes, "reads")]
    account = sorted({bonus for who, bonus in found if who == EVERY_CHARACTER})
    character = sorted({bonus for who, bonus in found if who != EVERY_CHARACTER})
    if both := set(account) & set(character):
        raise FactNotFound(f"the minor bonuses {sorted(both)} are read for one character and for all")
    return {"account": [*account], "character": [*character]}


DIVINITY_MINOR_READS = Fact(
    name="divinity_minor_reads",
    at=WHOLE_FILE,
    about="which gods' minor link bonuses add up over every character, and which count for the one playing",
    read=Pieces(
        anchor=Literal("Bonus_Minor"),
        pieces=(Each('Divinity("Bonus_Minor", $who, $bonus)', into="reads"),),
        holes={"who": Raw(), "bonus": Raw()},
        record=_record,
    ),
    gives=DivinityMinorReadsRecord,
    place=Place("Divinity"),
)
