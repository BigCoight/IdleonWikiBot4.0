"""Which opponents each Summoning stone fields.

The summoning screen picks the current opponent by the stone being played
(``this._GenINFO[146]``), as a position in ``SummonEnemies[0]``::

    this._GenINFO[132] = 0==this._GenINFO[146] ? CL.SummonEnemies[0].indexOf("Pet1")+progress
        : 9==this._GenINFO[146] ? Math.round(CL.SummonEnemies[0].indexOf("rift1")+...)
        : ...
        : CL.SummonEnemies[0].indexOf(CL.DeathNoteMobs[c.asNumber(this._GenINFO[146])-1|0][progress])

so stone 0 starts at one opponent and walks on from it, a few other stones do the
same from their own first opponent, and every other stone ``k`` fields the
monsters of ``DeathNoteMobs[k - offset]``, in that list's order.

A stone is playable while its wins are fewer than its fights, which the screen
counts as::

    this._DN5 = 0==n ? 9 : 7==n ? m._customBlock_Thingies("W7sumfightsunlocked",0,0)
        : CL.DeathNoteMobs[n-1].length

with ``W7sumfightsunlocked`` a constant (``if("W7sumfightsunlocked"==e)return 18;``).
A stone with its own count fields that many fights; every other stone fields
its whole Deathnote list.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact
from idleonwikibot.facts.shapes.anchors import Name
from idleonwikibot.facts.shapes.composite import OneOf, Within
from idleonwikibot.facts.shapes.holes import Int, Text
from idleonwikibot.facts.shapes.ladder import AllOf, Ladder
from idleonwikibot.facts.shapes.pieces import Pieces, Same
from idleonwikibot.facts.shapes.rules import Returned
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place


class SummoningStonesRecord(Model):
    """The ``summoning_stones`` record."""

    first_opponent: dict[str, str]
    deathnote_offset: int
    fights: dict[str, int]


#: The stone being played, and the opponent the screen picks for it.
STONE, OPPONENT = "this._GenINFO[146]", "this._GenINFO[132]"
#: Each stone's first opponent, then the Deathnote list every other stone reads.
CHOICE = Ladder(
    AllOf(((f"$stone == {STONE}", {"stone": Int()}),)),
    Within("CustomLists.h.SummonEnemies[0].indexOf($opponent)", {"opponent": Text()}, one=True),
    last=Within(f"CustomLists.h.DeathNoteMobs[{STONE} - $deathnote_offset]", {"deathnote_offset": Int()}, one=True),
    into="first_opponent",
    keyed="stone",
)
#: Each stone's count of fights, a number or a constant of the Thingies block,
#: then the Deathnote list's length for every other stone.
FIGHTS = Ladder(
    AllOf((("$stone == $_", {"stone": Int()}),)),
    OneOf((
        ("number", "$fights", {"fights": Int()}),
        ("constant", "Thingies($fights, 0, 0)", {"fights": Returned("Thingies", Int())}),
    ), key=None),
    last=Within("CustomLists.h.DeathNoteMobs[$_ - 1].length", {}),
    into="fights",
    keyed="stone",
)

SUMMONING_STONES = Fact(
    name="summoning_stones",
    at=WHOLE_FILE,
    about="the first opponent of each Summoning stone that walks on from one, the Deathnote offset of the rest,"
    " and the stones with their own count of fights",
    read=Pieces(
        (f"{OPPONENT} = $choice", Same("this._DN5 = $fights")),
        {"choice": CHOICE, "fights": FIGHTS},
        anchor=(Name("SummonEnemies"), Name("_DN5")),
        spread=("choice", "fights"),
    ),
    gives=SummoningStonesRecord,
    place=Place("Summoning"),
)
