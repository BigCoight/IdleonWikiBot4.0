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

import re

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import text_of
from idleonwikibot.core.extract.facts import (
    WHOLE_FILE,
    Fact,
    FactNotFound,
    OneRow,
    Record,
)
from idleonwikibot.models.world7.coral_rules import CoralRules

NUMBER = r"(\d+(?:\.\d+)?(?:e\d+)?|\.\d+)"
LV = r'c\.asNumber\(a\.engine\.getGameAttribute\("OptionsListAccount"\)\[Math\.round\(427\+t\)\]\)'


def _one(pattern: str, text: str, what: str) -> tuple[str, ...]:
    found = set(re.findall(pattern, text))
    if len(found) != 1:
        raise FactNotFound(f"{what}: {len(found)} different matches of its rule")
    one = found.pop()
    return one if isinstance(one, tuple) else (one,)


def _bonus(expression: str) -> dict[str, object]:
    """``{"kind": "linear", "per": c}`` or ``{"kind": "curve", "most": c, "half": d}``."""
    linear = re.fullmatch(r"(?:Math\.round\()?(?:" + NUMBER + r"\*)?" + LV + r"\)?", expression)
    if linear:
        return {"kind": "linear", "per": float(linear.group(1) or 1)}
    curve = re.fullmatch(LV + r"/\(" + NUMBER + r"\+" + LV + r"\)\*" + NUMBER, expression)
    if curve:
        return {"kind": "curve", "most": float(curve.group(2)), "half": float(curve.group(1))}
    raise FactNotFound(f"CoralKidUpgBonus: a bonus of another shape: {expression[:80]}")


def read_coral_rules(root: Node, source: bytes) -> Record:
    """The constants above.

    Raises:
        FactNotFound: If a rule is missing or not the shape above.
    """
    text = text_of(root, source)
    cost = _one(
        r'"CoralKidUpgCost"==e\)return (\d+)==t\?' + NUMBER + r"\*Math\.pow\(" + NUMBER + r",t\)\*Math\.pow\(" + NUMBER
        + "," + LV + r"\):" + NUMBER + r"\*Math\.pow\(" + NUMBER + r",t\)\*Math\.pow\(" + NUMBER + "," + LV + r"\);",
        text, "CoralKidUpgCost",
    )
    special, cost = int(cost[0]), cost[1:]
    if cost[0] != cost[3] or cost[1] != cost[4]:
        raise FactNotFound("CoralKidUpgCost: the two branches differ in more than the level growth")
    chain = _one(r'"CoralKidUpgBonus"==e\)return ([^;]*);', text, "CoralKidUpgBonus")[0]
    bonuses: list[dict[str, object]] = []
    rest = chain
    while (branch := re.match(r"(\d+)==t\?", rest)) is not None:
        if int(branch.group(1)) != len(bonuses):
            raise FactNotFound(f"CoralKidUpgBonus: branch {branch.group(1)} out of order")
        body, _, rest = rest[branch.end():].partition(":")
        # A branch ends at the first ':'; no bonus expression holds one.
        bonuses.append(_bonus(body))
    bonuses.append(_bonus(rest))
    unlocks = _one(r'_GenINFO\[118\]="([\d,]+)"', text, "the Coral Kid's unlock levels")[0]
    first = _one(
        NUMBER + r'<=c\.asNumber\(a\.engine\.getGameAttribute\("Divinity"\)\[24\]\)\)if\([^;]*?-' + NUMBER + ","
        + NUMBER + r">c\.randomFloat\(\)",
        text, "the Coral Kid's first unlock",
    )
    shrine = _one(r'Spelunk"\)\[4\]\[6\]\)>i-18\?Math\.round\([^+]*\+' + NUMBER + r"\+", text,
                  "the Dancing Coral's shrine levels")
    bonus_from = _one(
        r'"DancingCoralBonus",t,999\)\*Math\.max\(0,c\.asNumber\(a\.engine\.getGameAttribute\("TowerInfo"\)\['
        r"Math\.round\(18\+t\)\]\)-" + NUMBER + r"\)",
        text, "DancingCoralBonus",
    )
    currencies = _one(r'this\._DT1="([^"]*)",this\._DT1="BUY_THIS_DANCE_FOR_"', text, "the Dancing Coral's corals")[0]
    return {
        "dancing_currencies": [one for one in currencies.split(";") if one],
        "kid_base": float(cost[0]),
        "kid_position_growth": float(cost[1]),
        "kid_level_growth": [float(cost[2]) if at == special else float(cost[5]) for at in range(len(bonuses))],
        "kid_bonuses": bonuses,
        "kid_unlock_levels": [float(one) for one in unlocks.split(",")],
        "kid_first_cost": float(first[0]),
        "kid_first_chance": float(first[2]),
        "shrine_levels": float(shrine[0]),
        "bonus_from": float(bonus_from[0]),
    }


CORAL_RULES = Fact(
    name="coral_rules",
    at=WHOLE_FILE,
    about="the Coral Kid's costs, bonuses and unlocks, and the Dancing Coral's shrine levels",
    read=read_coral_rules,
    gives=CoralRules,
    publish=OneRow("coral", category="Worlds/7"),
)
