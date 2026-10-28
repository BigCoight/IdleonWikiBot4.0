"""The scores a colosseum's chests need, read from the code that spawns them.

When a colosseum ends, its chests are spawned one comparison at a time::

    for (e = 0; 3 > e;) s = e++, score > ColosseumInfo[n-1][6] * Math.pow(s, 5) && CreateMonster("ChestA" + n, ...)
    for (e = 0; 2 > e;) s = e++, score > ColosseumInfo[n-1][7] * Math.pow(s + 1, 4) && CreateMonster("ChestB" + n, ...)

and the gold chests the same way, in a callback run after the last wave. A
record per chest kind keeps the comparison's right side as the game writes it,
how many times the loop runs, and the two terms the side reads: the
colosseum's number and the loop's counter. The repository runs the side with
both bound.

**The score is ``_GenINFO[31]``** of the colosseum's actor: the comparison's
left side. A comparison of anything else is not a chest's.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact
from idleonwikibot.facts.world_1.colosseum.spawns_reader import ScoreSpawns
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place


class ColosseumChestsChest(Model):
    """One of ``ColosseumChestsRecord.chests``."""

    chest: str
    count: int
    expression: str
    colosseum: str
    counter: str


class ColosseumChestsRecord(Model):
    """The ``colosseum_chests`` record."""

    chests: list[ColosseumChestsChest]


COLOSSEUM_CHESTS = Fact(
    name="colosseum_chests",
    at=WHOLE_FILE,
    about="the score each of a colosseum's chests needs",
    read=ScoreSpawns(score="_GenINFO[31]", info="ColosseumInfo"),
    gives=ColosseumChestsRecord,
    place=Place("Colosseum"),
)
