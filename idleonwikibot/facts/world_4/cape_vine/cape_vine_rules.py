"""The Cape Vine's rules: which capes it takes, what a cape gives, and its golden vines.

``Gallery("CapevineBonusesSystemON")`` is on once a map's portal is open::

    0 >= KillsLeft2Advance[100][0] ? 1 : 0

``Gallery("InitializeCapeBonuses")`` gives each deposited cape's
``Weapon_Power,STR,AGI,WIS,LUK,Defence`` and its two ``UQ`` bonuses, each times
``Gallery("CapevineBonusMulti", slot)``::

    Stuff2("GoldCapeVinesOwned") > slot || slot == 999
        ? 1 + (Spelunk[54].length + Companions(105)) / 100
        : .25 * (1 + (Spelunk[54].length + Companions(105)) / 100)

The bonus slots add into ``CapeVineBonTOT``; each stat is set there from another total, so only
the last deposited cape's stats count::

    CapeVineBonTOT[stat] = PremHatBonTOT[stat] + CapevineBonusMulti(slot) * cape[stat]

``Stuff2("GoldCapeVinesOwned")`` is ``round(1 + OptionsListAccount[669] + 3 * Thingies("Have_ban_o"))``,
plus ``Summoning("EventShopOwned", 69)`` (1 once that event shop upgrade is bought) where the build adds it;
the screen sells the next golden vine at class level ``1000 + 500 * OptionsListAccount[669]``,
and deposits every cape found that is not in the inventory, but one, on opening::

    "EquipmentCape1" != s && "aCape" == ItemDefinitionsGET[s].typeGen && 69420 != ItemDefinitionsGET[s].lvReqToCraft
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, Record
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.holes import Code, HoleType, Int, Number, Text
from idleonwikibot.facts.shapes.join import InBranch, Join
from idleonwikibot.facts.shapes.pieces import Pieces
from idleonwikibot.facts.shapes.variants import Variants
from idleonwikibot.models.world_4.cape_vine.cape_vine_rules import CapeVineRules
from idleonwikibot.repos._core.places import Place

#: What ``Thingies`` puts before a bundle's name to ask whether the account bought it.
HAVE = "Have_"

GOLDEN: dict[str, HoleType] = {"goldenStart": Int(), "boughtSlot": Int(), "bundleVines": Int(), "have": Text(prefix=HAVE)}


def _record(holes: dict[str, Json]) -> Record:
    stats = holes["stats"]
    split: list[Json] = list(stats.split(",")) if isinstance(stats, str) else []
    return {
        **{name: value for name, value in holes.items() if name not in {"stats", "have", "all"}},
        "stats": split,
        "bundle": str(holes["have"]).removeprefix(HAVE),
    }


CAPE_VINE_RULES = Fact(
    name="cape_vine_rules",
    at=WHOLE_FILE,
    about="the Cape Vine's capes, bonus multiplier, golden vines and unlock",
    read=Join({
        "on": InBranch("Gallery", "CapevineBonusesSystemON", Pieces(
            pieces=("0 >= KillsLeft2Advance[$unlockMap][0] ? 1 : 0",), holes={"unlockMap": Int()})),
        "multi": InBranch("Gallery", "CapevineBonusMulti", Pieces(
            pieces=('Stuff2("GoldCapeVinesOwned", 0, 0) > t || $all == t'
                    " ? 1 + (Spelunk[$deposited].length + Companions($companion)) / $per"
                    " : $plain * (1 + (Spelunk[$deposited].length + Companions($companion)) / $per)",),
            holes={"all": Int(), "deposited": Int(), "companion": Int(), "per": Int(), "plain": Number(low=0, high=1)})),
        "golden": InBranch("Stuff2", "GoldCapeVinesOwned", Variants((
            Pieces(
                pieces=("round($goldenStart + (OptionsListAccount[$boughtSlot] + ($bundleVines * Thingies($have, 0, 0)"
                        ' + Summoning("EventShopOwned", $eventShopVine, 0))))',),
                holes={**GOLDEN, "eventShopVine": Int()}),
            Pieces(
                pieces=("round($goldenStart + (OptionsListAccount[$boughtSlot] + $bundleVines * Thingies($have, 0, 0)))",),
                holes=GOLDEN),
        ))),
        "stats": InBranch("Gallery", "InitializeCapeBonuses", Pieces(
            pieces=("DNSM.h.GalleryDT = $stats", "d = $statStart.h[d]", "$total.h[n] = d"),
            holes={"stats": Text(), "total": Code(), "statStart": Code()})),
        "screen": Pieces(
            anchor=Literal("Reach_class_Lv._"),
            pieces=('"Reach_class_Lv._" + round(round($levelBase + $levelStep * OptionsListAccount[$_]))',),
            holes={"levelBase": Int(), "levelStep": Int()}),
        "deposit": Pieces(
            anchor=Literal("CapeVineBG.png"),
            pieces=('$autoSkipped != (s = e[n++]) && $kind == ItemDefinitionsGET.h["" + s].h.typeGen'
                    ' && $uncraftable != ItemDefinitionsGET.h["" + s].h.lvReqToCraft && $$$',),
            holes={"autoSkipped": Text(), "kind": Text(), "uncraftable": Int()}),
    }, flat=True, record=_record),
    gives=CapeVineRules,
    place=Place("Cape Vine"),
)
