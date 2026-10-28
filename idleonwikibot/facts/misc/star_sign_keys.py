"""The key each star sign's bonuses are totalled under, read from the game's code.

A star sign's bonuses are text in ``StarSigns`` ("+5%_Mining_Efficency"), but
the formulas read them by key: Mining Efficiency reads
``DNSM.StarSigns["MiningEff"]``. The key is written in code, one block per
sign::

    if (D.contains(DNSM.StarSignsDL, "4")) {
        DNSM.StarSigns.MiningEff = 5 + DNSM.StarSigns.MiningEff;
        DNSM.StarSigns.MultiOre = 20 + DNSM.StarSigns.MultiOre;
    }

so this reads every such block: the sign's number and the keys it adds to, in
the order the block adds them, which is the order of the sign's bonuses.

**A sign with no block adds to no key** and is absent. A block naming a sign
twice keeps the first and is reported in ``repeated``.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.facts.shapes.anchors import Name
from idleonwikibot.facts.shapes.gathered import Keys
from idleonwikibot.facts.shapes.holes import Text
from idleonwikibot.facts.shapes.pieces import Each, Pieces
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place


class StarSignKeysRecord(Model):
    """The ``star_sign_keys`` record."""

    signs: dict[str, list[str]]
    repeated: list[Json]


STAR_SIGN_KEYS = Fact(
    name="star_sign_keys",
    at=WHOLE_FILE,
    about="the DNSM.StarSigns key each star sign's bonuses are totalled under",
    read=Pieces(
        anchor=Name("StarSignsDL"),
        pieces=(
            Each(
                "if ($_.contains(DNSM.h.StarSignsDL, $sign)) { $$$keys }",
                into="signs", keyed="sign", repeated="repeated",
            ),
        ),
        holes={"sign": Text(), "keys": Keys("DNSM.h.StarSigns.h")},
    ),
    gives=StarSignKeysRecord,
    place=Place("Star Signs"),
)
