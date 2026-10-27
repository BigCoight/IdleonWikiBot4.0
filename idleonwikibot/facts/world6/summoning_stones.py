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
from idleonwikibot.facts.shapes.one.summoning_stones import SummoningStones
from idleonwikibot.models._core.base import Model


class SummoningStonesRecord(Model):
    """The ``summoning_stones`` record."""

    first_opponent: dict[str, str]
    deathnote_offset: int
    fights: dict[str, int]


SUMMONING_STONES = Fact(
    name="summoning_stones",
    at=WHOLE_FILE,
    about="the first opponent of each Summoning stone that walks on from one, the Deathnote offset of the rest,"
    " and the stones with their own count of fights",
    read=SummoningStones(),
    gives=SummoningStonesRecord,
)
