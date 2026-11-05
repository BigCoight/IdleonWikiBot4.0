"""The Hat Rack's rules: which hats it takes, what a hat gives, and the multiplier on it.

``Gallery("PremHatBonusesSystemON")`` is on once a map's portal is open::

    0 >= KillsLeft2Advance[50][0] ? 1 : 0

``Gallery("InitializePremHatBonuses")`` adds each deposited hat's
``Weapon_Power,STR,AGI,WIS,LUK,Defence`` and its two ``UQ`` bonuses into ``PremHatBonTOT``,
each times ``Gallery("HatrackBonusMulti")``::

    1 + (Spelunk[46].length + (Companions(31) + 10 * Summoning("EventShopOwned", 30, 0)
        + (Minehead("BonusQTY", 21, 0) + SushiStuff("RoG_BonusQTY", 36, 0)))) / 100

The screen deposits on opening every hat found (``Cards[1]``) that is neither deposited nor in
the inventory, of::

    "PREMIUM_HELMET" == ItemDefinitionsGET[s].Type && "aHelmetMTX" == ItemDefinitionsGET[s].typeGen
        && 69420 != ItemDefinitionsGET[s].lvReqToCraft
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, Record
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.holes import Int, Text
from idleonwikibot.facts.shapes.join import InBranch, Join
from idleonwikibot.facts.shapes.pieces import Pieces
from idleonwikibot.models.world_3.hat_rack.hat_rack_rules import HatRackRules
from idleonwikibot.repos._core.places import Place


def _record(holes: dict[str, Json]) -> Record:
    stats = holes["stats"]
    split: list[Json] = list(stats.split(",")) if isinstance(stats, str) else []
    return {**{name: value for name, value in holes.items() if name != "stats"}, "stats": split}


HAT_RACK_RULES = Fact(
    name="hat_rack_rules",
    at=WHOLE_FILE,
    about="the Hat Rack's hats, bonus multiplier and unlock",
    read=Join({
        "on": InBranch("Gallery", "PremHatBonusesSystemON", Pieces(
            pieces=("0 >= KillsLeft2Advance[$unlockMap][0] ? 1 : 0",), holes={"unlockMap": Int()})),
        "multi": InBranch("Gallery", "HatrackBonusMulti", Pieces(
            pieces=("1 + (Spelunk[$deposited].length + (Companions($companion)"
                    ' + $eventTimes * Summoning("EventShopOwned", $eventUpgrade, 0)'
                    ' + (Minehead("BonusQTY", $opponent, 0) + SushiStuff("RoG_BonusQTY", $sushi, 0)))) / $per',),
            holes={"deposited": Int(), "companion": Int(), "eventTimes": Int(), "eventUpgrade": Int(),
                   "opponent": Int(), "sushi": Int(), "per": Int()})),
        "stats": InBranch("Gallery", "InitializePremHatBonuses", Pieces(
            pieces=("DNSM.h.GalleryDT = $stats",), holes={"stats": Text()})),
        "deposit": Pieces(
            anchor=Literal("HatRackBG.png"),
            pieces=('$itemType == ItemDefinitionsGET.h["" + s].h.Type && $kind == ItemDefinitionsGET.h["" + s].h.typeGen'
                    ' && $uncraftable != ItemDefinitionsGET.h["" + s].h.lvReqToCraft && $$$',),
            holes={"itemType": Text(), "kind": Text(), "uncraftable": Int()}),
    }, flat=True, record=_record),
    gives=HatRackRules,
    place=Place("Hat Rack"),
)
