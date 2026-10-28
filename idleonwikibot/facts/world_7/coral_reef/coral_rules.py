"""The Coral Kid's and the Dancing Coral's rules, which the game keeps in code.

``_customBlock_Thingies`` and the Coral Kid's screen::

    "CoralKidUpgCost":  1==t ? 1e7*Math.pow(6,t)*Math.pow(1.25,LV) : 1e7*Math.pow(6,t)*Math.pow(1.1,LV)
    "CoralKidUpgBonus": 0==t ? 10*LV : 1==t ? Math.round(2*LV) : 2==t ? LV/(25+LV)*20 : ... : LV/(40+LV)*100
    screen:             this._GenINFO[118]="0,600,900,1250,1700,2200"   (total Divinity level per upgrade)
                        if(2e7<=Divinity[24]) ... Divinity[24]-=2e7, .1>c.randomFloat() && unlock
    "DancingCoralBonus": perLevel * Math.max(0, TowerInfo[18+t] - 200)
    shrine max level:   Spelunk[4][6] > i-18 ? Math.round(... + 100 + ...)
    Dancing Coral screen: this._DT1="Reef_Coral;Vibrant_Coral;...",this._DT1="BUY_DANCE_FOR_"+cost+"_"+name[s]

so each Kid upgrade costs ``kid_cost_bases[t]`` (``base * position_growth ** t``
for the first six; ``(2 * (t - 6) + step) ** (t - 6)`` for the ones the Menagerie
added, Singularity Mode's from ``kid_singularity_from``, paid in Singularity Spirals), growing by its ``level_growth`` per level; its bonus is ``per * level`` (``linear``) or
``most * level / (half + level)`` (``curve``); it unlocks at a total Divinity
level; the first unlock costs ``first_cost`` Divinity points with a
``first_chance`` chance a try. Each Dancing Coral raises its shrine's max level
by ``shrine_levels`` and grows from shrine level ``bonus_from``; dance ``s`` is
bought with ``dancing_currencies[s]``.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import (
    WHOLE_FILE,
    Fact,
    FactNotFound,
    Record,
)
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.facts.shapes.anchors import Literal, Name
from idleonwikibot.facts.shapes.branches import PerBranch
from idleonwikibot.facts.shapes.composite import OneOf, Terms
from idleonwikibot.facts.shapes.holes import Int, Number, Text
from idleonwikibot.facts.shapes.join import InBranch, Join
from idleonwikibot.facts.shapes.pieces import Pieces, Same
from idleonwikibot.facts.shapes.values import decimal, dug, number, table
from idleonwikibot.facts.shapes.variants import Variants
from idleonwikibot.models.world_7.coral_reef.coral_rules import CoralRules
from idleonwikibot.repos._core.places import Place

#: An upgrade's level, as the rules read it.
LV = "OptionsListAccount[round($_ + 427)]"
NUMBER = Number()

#: ``CoralKidUpgCost``: the first upgrades grow the cost by their own factor per level; the ones the
#: Menagerie adds cost ``(2 * (t - first) + c) ** (t - first)``, grown per level by a factor of their own.
LV_NEW = "OptionsListAccount[round($_ - $first + 616)]"
COST = InBranch("Thingies", "CoralKidUpgCost", Variants((Pieces(
    (f"$_ == $special ? $base * pow($position, $_) * pow($special_growth, {LV})"
     f" : $_ < $first ? $base * pow($position, $_) * pow($growth, {LV})"
     f" : ($_ == $late || $_ == $later) ? pow(($_ - $first) * 2 + $step_late, $_ - $first) * pow($growth_late, {LV_NEW})"
     f" : pow(($_ - $first) * 2 + $step, $_ - $first) * pow($growth_new, {LV_NEW})",),
    holes={"special": Int(), "base": NUMBER, "position": NUMBER, "special_growth": NUMBER, "growth": NUMBER,
           "first": Int(), "late": Int(), "later": Int(), "step_late": Int(), "step": Int(),
           "growth_late": NUMBER, "growth_new": NUMBER},
), Pieces(
    # Six upgrades, each growing by its own factor per level.
    (f"$_ == $special ? $base * pow($position, $_) * pow($special_growth, {LV})"
     f" : $base * pow($position, $_) * pow($growth, {LV})",),
    holes={"special": Int(), "base": NUMBER, "position": NUMBER, "special_growth": NUMBER, "growth": NUMBER},
))))

#: ``CoralKidUpgBonus``: each upgrade's bonus, linear in its level or a curve.
BONUS = OneOf((
    ("linear", f"{LV} * $per", {"per": NUMBER}),
    ("linear", f"round({LV} * $per)", {"per": NUMBER}),
    ("none", "0", {}),
    ("one", f"round({LV})", {}),
    ("one", LV, {}),
    ("curve", f"{LV} / ({LV} + $half) * $most", {"half": NUMBER, "most": NUMBER}),
    # The upgrades the Menagerie adds read their level from a place of their own.
    ("linear", "round(OptionsListAccount[$at] * $per)", {"at": Int(), "per": NUMBER}),
    ("one", "round(OptionsListAccount[$at])", {"at": Int()}),
    ("curve", "round(OptionsListAccount[$at] * $most / (OptionsListAccount[$at] + $half))",
     {"at": Int(), "half": NUMBER, "most": NUMBER}),
))
BONUSES = InBranch("Thingies", "CoralKidUpgBonus", PerBranch(arm=BONUS, record=lambda read: {"keys": read.keys, "otherwise": read.otherwise}))

#: The screen's unlock levels, its first unlock's cost and chance, the shrine's levels, and the dances' corals.
UNLOCKS = Pieces((Same("this._GenINFO[118] = $unlocks"),), holes={"unlocks": Text()}, anchor=Name("_DivPTS"))
FIRST = Pieces(
    ("Divinity[24] >= $cost", Same("Divinity[24] = Divinity[24] - $cost, $chance > random.randomFloat()")),
    holes={"cost": NUMBER, "chance": Number()}, anchor=Literal("Divinity"),
)
SHRINE = Pieces(
    (Same("$_ >= 18 && Spelunk[4][6] > $_ - 18 ? round($sum) : $_"),),
    holes={"sum": Terms(kinds=(("$_", {}),))}, anchor=Literal("Spelunk"),
)
FROM = InBranch("Thingies", "DancingCoralBonus", Pieces(
    ('$_ == 999 ? $_ : Thingies("DancingCoralBonus", $_, 999) * max(0, TowerInfo[round($_ + 18)] - $from)',),
    holes={"from": NUMBER},
))
DANCES = Variants(tuple(
    Pieces(
        (Same(f'$$$, this._DT1 = $currencies, this._DT1 = "{label}" + $$$, $$$'),),
        holes={"currencies": Text()}, anchor=Literal(label),
    )
    for label in ("BUY_DANCE_FOR_", "BUY_THIS_DANCE_FOR_")
))


def _bonus(arm: dict[str, Json]) -> dict[str, Json]:
    if arm["kind"] == "curve":
        return {"kind": "curve", "most": arm["most"], "half": arm["half"]}
    return {"kind": "linear", "per": arm.get("per", 1.0)}


def _growth(cost: dict[str, Json], at: int) -> float:
    """The factor upgrade ``at``'s cost grows by per level."""
    if at < number(cost.get("first", at + 1)):
        return decimal(cost["special_growth"] if at == cost["special"] else cost["growth"])
    return decimal(cost["growth_late"] if at in (cost["late"], cost["later"]) else cost["growth_new"])


def _base(cost: dict[str, Json], at: int) -> float:
    """Upgrade ``at``'s cost at level 0."""
    if at < number(cost.get("first", at + 1)):
        return float(number(cost["base"]) * number(cost["position"]) ** at)
    first = dug(cost, int, "first")
    step = number(cost["step_late"] if at in (cost["late"], cost["later"]) else cost["step"])
    return float(((at - first) * 2 + step) ** (at - first))


def _record(parts: dict[str, Json]) -> Record:
    """The constants above.

    Raises:
        FactNotFound: If the bonuses' branches are out of order.
    """
    read = table(parts, "bonuses")
    keys = table(read, "keys")
    if list(keys) != [str(at) for at in range(len(keys))]:
        raise FactNotFound(f"CoralKidUpgBonus: branches out of order: {list(keys)}")
    # The branches past the last upgrade return 0 (1.23); before that the last upgrade was the fall-through.
    arms = [table(arm) for arm in (*keys.values(), read["otherwise"])]
    bonuses: list[Json] = [_bonus(arm) for arm in arms if arm["kind"] != "none"]
    cost = table(parts, "cost")
    return {
        "dancing_currencies": [one for one in dug(parts, str, "dances", "currencies").split(";") if one],
        "kid_base": cost["base"],
        "kid_position_growth": cost["position"],
        "kid_level_growth": [_growth(cost, at) for at in range(len(bonuses))],
        "kid_cost_bases": [_base(cost, at) for at in range(len(bonuses))],
        "kid_bonuses": bonuses,
        "kid_unlock_levels": [float(one) for one in dug(parts, str, "unlocks", "unlocks").split(",")],
        "kid_first_cost": table(parts, "first")["cost"],
        "kid_first_chance": table(parts, "first")["chance"],
        "kid_singularity_from": cost.get("first"),
        "shrine_levels": table(parts, "shrine", "sum")["base"],
        "bonus_from": table(parts, "from")["from"],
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
    place=(Place("Coral Reef", "Coral Kid"), Place("Coral Reef", "Dancing Coral")),
)
