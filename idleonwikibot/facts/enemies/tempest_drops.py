"""What a monster drops in Tempest Form, which the game keeps in code.

``_customBlock_Windwalker``, each rule reading ``t``, the quantity of the
monster's first drop (``MonsterDrops[mob][0][2]``, its coins)::

    "CompassDustType":    145e3==floor(t)||72e3==floor(t)||... ? 0 : 310==floor(t)||... ? 1 : ... :
                          5e3<=t ? Math.min(floor(t/35)%4,3) : 1e3<=t ? Math.min(floor(t/35)%3,2) : 350<=t ? ... : 0
    "CompassDustQTYbase": 3<=TYPE ? Math.pow(Math.max(1,t-4999)/3,.9) : ... : Math.pow(Math.max(1,t)/2,.9)
    "TempestWepDrop":     5>floor(t/3)%16 ? (unlocked ? floor(t/3)%16 : -1) : 670==t||... ? 4 : 1850==t||... ? 3 : -1
    "TempestRingDrop":    9>floor(t/2)%42 ? (unlocked ? floor(t/2)%42 : -1) : 460==t||... ? 3 : -1
    "MobWeakness":        Math.round(t/17)%4
    "TempestWepDropChance" 625e-6 * ...,  "TempestRingDropChance" 5e-4 * ...,
    "TempestStoneDropChance" .0025 * ..., "TempestNovadustChance" 1e-4 * ...,
    "TempestMedallionDropChance" ... * 1/(5e3*Math.pow(1+floor(MAP/50),3))
    AFK info:             "FIGHTING"==AFKtype ? (Defence/2, 1.5*Defence)      (accuracy for 5% and 100% to hit)

(``floor()`` Math.floor.) A dust type is the one whose listed quantities hold ``t``,
else the first range ``t`` reaches: ``floor(t / per) % modulo``, at most ``most``;
its base quantity ``((max(1, t - after)) / divide) ** power`` for the first of
``quantities`` its type reaches. A weapon (``EquipmentBowsTempest<n>``) or ring
(``EquipmentRingsTempest<n>``) is ``floor(t / per) % modulo`` below ``below``, else
the one whose listed quantities hold ``t``, else none. Chances are before the
player's own bonuses; a medallion's is ``1 / (medallion_base * (1 + floor(map /
medallion_per) ** medallion_power)``. The accuracy a fighting monster needs
is its defence over ``accuracy_low_divide`` to hit 5% of the time, times
``accuracy_high_times`` to hit always.

The chains are read link by link on the canonical tree; a chance is the number
its rule's product starts with, as the bundle writes it.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, Record
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.composite import Steps, Within
from idleonwikibot.facts.shapes.gathered import Coefficient
from idleonwikibot.facts.shapes.holes import Int, Number
from idleonwikibot.facts.shapes.join import InBranch, Join, Read
from idleonwikibot.facts.shapes.links import KindRule, Listed
from idleonwikibot.facts.shapes.pieces import Pieces, Same
from idleonwikibot.facts.shapes.values import entries, table
from idleonwikibot.models.enemies.tempest_drops import TempestDrops
from idleonwikibot.repos._core.places import Place

#: The dispatch function every rule here is a branch of.
BLOCK = "Windwalker"
NUMBER = Number()
COUNT = Int()

#: Dust quantity by dust type: each type from a threshold on, the last from 0.
DUST = Steps(
    test=('Windwalker("CompassDustType", $_, 0) >= $type_from', {"type_from": NUMBER}),
    then=("pow(max(1, $_ - $after) / $divide, $power)", {"after": NUMBER, "divide": NUMBER, "power": NUMBER}),
    final=("pow(max(1, $_) / $divide, $power)", {"divide": NUMBER, "power": NUMBER}),
    into="steps",
    last="last",
)
#: Gear by coins: below a count of a cycle, the listed kinds.
GEAR = Pieces(
    ("$below > floor($_ / $per) % $modulo ? $_ : $listed",),
    holes={"below": COUNT, "per": COUNT, "modulo": COUNT, "listed": Listed(by_kind=False)},
)
#: The AFK info's accuracy: a fighting monster's defence over ``low``, times ``high``.
ACCURACY = Pieces(
    (Same("$_.push($_.h.Defence / $low), $_.push($_.h.Defence * $high)"),),
    holes={"low": NUMBER, "high": NUMBER}, anchor=Literal("FIGHTING"),
)
#: A medallion's chance's divisor.
MEDALLION = Within("1 / (pow(floor(CurrentMap / $per) + 1, $power) * $base)", {"per": COUNT, "power": NUMBER, "base": NUMBER})
#: Each chance, by its field and its branch: the number its product starts with.
CHANCES = (
    ("weapon_chance", "TempestWepDropChance"), ("ring_chance", "TempestRingDropChance"),
    ("stone_chance", "TempestStoneDropChance"), ("novadust_chance", "TempestNovadustChance"),
)


def _record(parts: dict[str, Json]) -> Record:
    """The rules, as the model lays them out."""
    dust, medallion, accuracy = table(parts["dust_quantities"]), table(parts["medallion"]), table(parts["accuracy"])
    last = table(dust["last"])
    return {
        "dust_types": parts["dust_types"],
        "dust_quantities": [
            *entries(dust, "steps"), {"type_from": 0.0, "after": 0.0, "divide": last["divide"], "power": last["power"]},
        ],
        "weapons": parts["weapons"],
        "rings": parts["rings"],
        "weakness_per": table(parts["weakness"])["per"],
        "weakness_modulo": table(parts["weakness"])["modulo"],
        **{name: parts[name] for name, _key in CHANCES},
        "medallion_base": medallion["base"],
        "medallion_per": medallion["per"],
        "medallion_power": medallion["power"],
        "accuracy_low_divide": accuracy["low"],
        "accuracy_high_times": accuracy["high"],
    }


TEMPEST_DROPS = Fact(
    name="tempest_drops",
    at=WHOLE_FILE,
    about="what a monster drops in Tempest Form: dust, weapon and ring by its coins, and each drop's chance",
    read=Join(
        {
            "dust_types": InBranch(BLOCK, "CompassDustType", Read(KindRule())),
            "dust_quantities": InBranch(BLOCK, "CompassDustQTYbase", Read(DUST)),
            "weapons": InBranch(BLOCK, "TempestWepDrop", GEAR),
            "rings": InBranch(BLOCK, "TempestRingDrop", GEAR),
            "weakness": InBranch(BLOCK, "MobWeakness", Pieces(("round($_ / $per) % $modulo",), holes={"per": COUNT, "modulo": COUNT})),
            **{name: InBranch(BLOCK, key, Read(Coefficient())) for name, key in CHANCES},
            "medallion": InBranch(BLOCK, "TempestMedallionDropChance", Read(MEDALLION)),
            "accuracy": ACCURACY,
        },
        record=_record,
    ),
    gives=TempestDrops,
    place=Place("Enemies"),
)
