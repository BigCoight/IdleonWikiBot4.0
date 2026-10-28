"""What a Divinity blessing is paid in, and the most level it is bought to.

The blessing screen prices a god's next level at ``GodsInfo[g][4] *
GodsInfo[g][5] ^ level`` and takes it from the currency the god's index picks::

    0==g||8==g||4==g||2==g ? (Gaming[0] ...)       Bits
    : 1==g ? (Sailing[1][0] ...)                   Treasure
    : 3==g||6==g ? (Money ...)                     Coins
    : (Divinity[39] ...)                           Atoms (``GiveAtoms`` adds to it)

while the level is under ``Divinity("BlessingMaxLV")``, ``round(100 + ...)``:
100 before the Coral Kid, Minehead, vault and jelly bonuses that raise it.
"""

from __future__ import annotations

from dataclasses import dataclass

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, Record
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.logic.canonical import Canon, text
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.branches import PerBranch
from idleonwikibot.facts.shapes.holes import HoleRefused, Int
from idleonwikibot.facts.shapes.join import InBranch, Join
from idleonwikibot.facts.shapes.pieces import Pieces
from idleonwikibot.facts.shapes.values import table
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place

#: The game's store each currency is taken from, as the purchase reads it.
CURRENCIES = {
    "Gaming[0]": "Bits",
    "Sailing[1][0]": "Treasure",
    "Money": "Coins",
    "Divinity[39]": "Atoms",
}


@dataclass(frozen=True, slots=True)
class Currency:
    """The currency an arm of the purchase takes: the store it first reads into
    ``this._DN2``."""

    def read(self, node: Canon) -> str:
        reads = sorted(
            (one for one in node.walk() if one.kind == "assign" and len(one.children) == 2 and one.children[0].label == "_DN2"),
            key=lambda one: one.start,
        )
        if not reads:
            raise HoleRefused(f"`{text(node)[:60]}` reads no store into _DN2")
        store = text(reads[0].children[1])
        if store not in CURRENCIES:
            raise HoleRefused(f"a blessing is paid from {store[:80]!r}, which is no currency named here")
        return CURRENCIES[store]

    def describe(self) -> str:
        return "the currency a blessing is paid in"


def _record(parts: dict[str, Json]) -> Record:
    pay = table(parts, "pay")
    return {
        "currencies": dict(sorted(table(pay, "keys").items(), key=lambda one: int(one[0]))),
        "otherwise": pay["otherwise"], "maxLevel": table(parts, "most")["most"],
    }


class DivinityBlessingsRecord(Model):
    """The ``divinity_blessings`` record."""

    currencies: dict[str, str]
    otherwise: str
    max_level: int


DIVINITY_BLESSINGS = Fact(
    name="divinity_blessings",
    at=WHOLE_FILE,
    about="what a Divinity blessing is paid in, and the most level it is bought to",
    read=Join(
        {
            "pay": PerBranch(
                anchor=Literal("BlessingMaxLV"), around='Divinity("BlessingMaxLV", 0, 0) > $_ && $chain',
                arm=Currency(), record=lambda read: {"keys": read.keys, "otherwise": read.otherwise},
            ),
            "most": InBranch("Divinity", "BlessingMaxLV", Pieces(("round($most + $$$)",), holes={"most": Int()})),
        },
        record=_record,
    ),
    gives=DivinityBlessingsRecord,
    place=Place("Divinity"),
)
