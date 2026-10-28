"""Kills that hand time to another screen, and what that screen spends it on.

``MonsterKill`` holds a clause per talent whose enhancement turns kills into
time elsewhere::

    GetTalentNumber(1, 362) > .5 && TalentEnh(362) > .5 && .5 > random.randomFloat() && AFKcode("Pets", 3)

``AFKcode(key, t)`` adds ``t`` to one behaviour's elapsed counter
(``"Pets"``: ``ActorEvents_548._GenINFO[35]``), and that behaviour spends the
counter: each assignment whose value reads it is a place the time advances
(``OptionsListAccount[87] = this._GenINFO[35] + OptionsListAccount[87]``).
``callers`` says where a kill reaches ``MonsterKill`` at all.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact
from idleonwikibot.facts.shapes.holes import Int, Number, Text
from idleonwikibot.facts.shapes.join import InBlock, Join
from idleonwikibot.facts.shapes.pieces import Each, Pieces
from idleonwikibot.facts.shapes.spent import Callers, Spent
from idleonwikibot.models.world_4.breeding.kill_time import KillTime
from idleonwikibot.repos._core.places import Place

#: An enhanced talent's clause: the talent's own enhancement gates it.
SKIP = (
    "GetTalentNumber(1, $talent) > $_ && TalentEnh($talent) > $_ && $chance > random.randomFloat()"
    " && AFKcode($afk, $seconds)"
)

KILL_TIME = Fact(
    name="kill_time",
    at=WHOLE_FILE,
    about="kills that hand time to another screen through an enhanced talent, and what that screen spends it on",
    read=Join(
        {
            "skips": Spent(
                InBlock(
                    "MonsterKill",
                    Pieces(
                        pieces=(Each(SKIP, into="skips"),),
                        holes={"talent": Int(), "chance": Number(), "afk": Text(), "seconds": Number()},
                    ),
                ),
                rows="skips", key="afk", via="AFKcode",
            ),
            "callers": Callers("MonsterKill"),
        },
        flat=True,
    ),
    gives=KillTime,
    place=Place("Breeding"),
)
