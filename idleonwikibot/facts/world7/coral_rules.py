"""The Coral Kid's and the Dancing Coral's rules, which the game keeps in code.

``_customBlock_Thingies`` and the Coral Kid's screen::

    "CoralKidUpgCost":  1==t ? 1e7*Math.pow(6,t)*Math.pow(1.25,LV) : 1e7*Math.pow(6,t)*Math.pow(1.1,LV)
    "CoralKidUpgBonus": 0==t ? 10*LV : 1==t ? Math.round(2*LV) : 2==t ? LV/(25+LV)*20 : ... : LV/(40+LV)*100
    screen:             this._GenINFO[118]="0,600,900,1250,1700,2200"   (total Divinity level per upgrade)
                        if(2e7<=Divinity[24]) ... Divinity[24]-=2e7, .1>c.randomFloat() && unlock
    "DancingCoralBonus": perLevel * Math.max(0, TowerInfo[18+t] - 200)
    shrine max level:   Spelunk[4][6] > i-18 ? Math.round(... + 100 + ...)
    Dancing Coral screen: this._DT1="Reef_Coral;Vibrant_Coral;...",this._DT1="BUY_THIS_DANCE_FOR_"+cost+"_"+name[s]

so each Kid upgrade costs ``base * position_growth ** t``, growing by its
``level_growth`` per level; its bonus is ``per * level`` (``linear``) or
``most * level / (half + level)`` (``curve``); it unlocks at a total Divinity
level; the first unlock costs ``first_cost`` Divinity points with a
``first_chance`` chance a try. Each Dancing Coral raises its shrine's max level
by ``shrine_levels`` and grows from shrine level ``bonus_from``; dance ``s`` is
bought with ``dancing_currencies[s]``.
"""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.extract.facts import (
    WHOLE_FILE,
    Fact,
    FactNotFound,
    OneRow,
    Record,
)
from idleonwikibot.facts.shapes.anchors import Literal, Name
from idleonwikibot.facts.shapes.branches import PerBranch
from idleonwikibot.facts.shapes.holes import Int, Number, OneOf, Terms, Text
from idleonwikibot.facts.shapes.join import InBranch, Join
from idleonwikibot.facts.shapes.pieces import Pieces, Same
from idleonwikibot.models.world7.coral_rules import CoralRules

#: An upgrade's level, as the rules read it.
LV = "OptionsListAccount[round($_ + 427)]"
NUMBER = Number(0, 1e12)

#: ``CoralKidUpgCost``: one upgrade's level grows the cost by its own factor.
COST = InBranch("Thingies", "CoralKidUpgCost", Pieces(
    (f"$_ == $special ? $base * pow($position, $_) * pow($special_growth, {LV})"
     f" : $base * pow($position, $_) * pow($growth, {LV})",),
    holes={"special": Int(0, 99), "base": NUMBER, "position": NUMBER, "special_growth": NUMBER, "growth": NUMBER},
))

#: ``CoralKidUpgBonus``: each upgrade's bonus, linear in its level or a curve.
BONUS = OneOf((
    ("linear", f"{LV} * $per", {"per": NUMBER}),
    ("linear", f"round({LV} * $per)", {"per": NUMBER}),
    ("one", f"round({LV})", {}),
    ("one", LV, {}),
    ("curve", f"{LV} / ({LV} + $half) * $most", {"half": NUMBER, "most": NUMBER}),
))
BONUSES = InBranch("Thingies", "CoralKidUpgBonus", PerBranch(arm=BONUS, record=lambda read: {"read": read}))

#: The screen's unlock levels, its first unlock's cost and chance, the shrine's levels, and the dances' corals.
UNLOCKS = Pieces((Same("this._GenINFO[118] = $unlocks"),), holes={"unlocks": Text()}, anchor=Name("_DivPTS"))
FIRST = Pieces(
    ("Divinity[24] >= $cost", Same("Divinity[24] = Divinity[24] - $cost, $chance > random.randomFloat()")),
    holes={"cost": NUMBER, "chance": Number(0, 1)}, anchor=Literal("Divinity"),
)
SHRINE = Pieces(
    (Same("$_ >= 18 && Spelunk[4][6] > $_ - 18 ? round($sum) : $_"),),
    holes={"sum": Terms(kinds=(("$_", {}),))}, anchor=Literal("Spelunk"),
)
FROM = InBranch("Thingies", "DancingCoralBonus", Pieces(
    ('$_ == 999 ? $_ : Thingies("DancingCoralBonus", $_, 999) * max(0, TowerInfo[round($_ + 18)] - $from)',),
    holes={"from": NUMBER},
))
DANCES = Pieces(
    (Same('$$$, this._DT1 = $currencies, this._DT1 = "BUY_THIS_DANCE_FOR_" + $$$, $$$'),),
    holes={"currencies": Text()}, anchor=Literal("BUY_THIS_DANCE_FOR_"),
)


def _bonus(arm: dict[str, Any]) -> dict[str, object]:
    if arm["kind"] == "curve":
        return {"kind": "curve", "most": arm["most"], "half": arm["half"]}
    return {"kind": "linear", "per": arm.get("per", 1.0)}


def _record(parts: dict[str, Any]) -> Record:
    """The constants above.

    Raises:
        FactNotFound: If the bonuses' branches are out of order.
    """
    read = parts["bonuses"]["read"]
    if list(read.keys) != [str(at) for at in range(len(read.keys))]:
        raise FactNotFound(f"CoralKidUpgBonus: branches out of order: {list(read.keys)}")
    bonuses = [_bonus(arm) for arm in read.keys.values()] + [_bonus(read.otherwise)]
    cost = parts["cost"]
    return {
        "dancing_currencies": [one for one in parts["dances"]["currencies"].split(";") if one],
        "kid_base": cost["base"],
        "kid_position_growth": cost["position"],
        "kid_level_growth": [cost["special_growth"] if at == cost["special"] else cost["growth"] for at in range(len(bonuses))],
        "kid_bonuses": bonuses,
        "kid_unlock_levels": [float(one) for one in parts["unlocks"]["unlocks"].split(",")],
        "kid_first_cost": parts["first"]["cost"],
        "kid_first_chance": parts["first"]["chance"],
        "shrine_levels": parts["shrine"]["sum"]["base"],
        "bonus_from": parts["from"]["from"],
    }


CORAL_RULES = Fact(
    name="coral_rules",
    at=WHOLE_FILE,
    about="the Coral Kid's costs, bonuses and unlocks, and the Dancing Coral's shrine levels",
    read=Join(
        {"cost": COST, "bonuses": BONUSES, "unlocks": UNLOCKS, "first": FIRST, "shrine": SHRINE, "from": FROM,
         "dances": DANCES},
        record=_record,
    ),
    gives=CoralRules,
    publish=OneRow("coral", category="Worlds/7"),
)
