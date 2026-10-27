"""The monster whose kills give Scurge EXP, which the game keeps in the kill handler::

    "w7a6" == MonsterType && 1 == MenagerieStuff("ScurgeUnlocked", 0, 0)
        && (Menagerie[0][7] += MenagerieStuff("ScurgeEXPgain", 0, 0))
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, OneRow
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.holes import Text
from idleonwikibot.facts.shapes.pieces import Pieces
from idleonwikibot.models.world_7.the_clamworks.scurge_kill import ScurgeKill
from idleonwikibot.repos._core.places import Place

SCURGE_KILL = Fact(
    name="scurge_kill",
    at=WHOLE_FILE,
    about="the monster whose kills give Scurge EXP once the Scurgeworks is open",
    read=Pieces(
        anchor=Literal("ScurgeEXPgain"),
        pieces=(
            '$monster == $_._MonsterType && 1 == MenagerieStuff("ScurgeUnlocked", 0, 0)'
            ' && (Menagerie[0][7] = Menagerie[0][7] + MenagerieStuff("ScurgeEXPgain", 0, 0))',
        ),
        holes={"monster": Text()},
        record=lambda holes: dict(holes),
    ),
    gives=ScurgeKill,
    publish=OneRow("scurge_kill", place=Place("The Clamworks")),
)
