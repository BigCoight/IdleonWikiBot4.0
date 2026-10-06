"""The cauldrons' bubble requirements and the vials' rules, which the game keeps in code.

``_customBlock_CauldronStats`` and the vial drop::

    "MaxCauldronQTY": 0==N ? .01 : 1==N ? .15 : 2==N ? .75 : 3==N ? 5 : 4==N ? 20
                    : 1+Math.pow(3*(N-3),2.2)*Math.pow(1.3,N-3)          (N: bubbles unlocked)
    "VialCosts":    0==i ? AlchemyVialQTYreq[LV] : 3*(LV-1+1)            (LV: the vial's level)
    vial screen:    13>c.asNumber(CauldronInfo[4][0|this._DN4])          (upgradable below level 13)
    vial drop:      e._VialRNG=c.randomInt(1,100) ... e._VialRNG>=Math.round(100-AlchemyVialItemsPCT[v])

so a cauldron's next bubble needs ``unlock_fixed[N]`` of its bar while ``N`` is
below their count, and ``1 + (unlock_scale*(N-unlock_shift))**unlock_power *
unlock_growth**(N-unlock_shift)`` after; a vial's upgrade from level ``LV`` takes
``liquid_per_level * LV`` of its liquid, up to level ``vial_max_level``; a
dropped item finds its vial on a roll of 1 to ``vial_dice`` at or above
``vial_dice - chance``.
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
from idleonwikibot.models.world2.alchemy_rules import AlchemyRules

NUMBER = r"(\d+(?:\.\d+)?(?:e-?\d+)?|\.\d+)"
UNLOCKED = r'a\.engine\.getGameAttribute\("DNSM"\)\.h\.CauldStatDN1'
PCT = r'c\.asNumber\(a\.engine\.getGameAttribute\("CustomLists"\)\.h\.AlchemyVialItemsPCT'


def _one(pattern: str, text: str, what: str) -> tuple[str, ...]:
    found = set(re.findall(pattern, text))
    if len(found) != 1:
        raise FactNotFound(f"{what}: {len(found)} different matches of its rule")
    one = found.pop()
    return one if isinstance(one, tuple) else (one,)


def read_alchemy_rules(root: Node, source: bytes) -> Record:
    """The constants above.

    Raises:
        FactNotFound: If a rule is missing or not the shape above.
    """
    text = text_of(root, source)
    chain = _one(r'"MaxCauldronQTY"==e\)return ([^;]*);', text, "MaxCauldronQTY")[0]
    steps = re.findall(r"(\d+)==" + UNLOCKED + r"\?" + NUMBER + ":", chain)
    if [int(at) for at, _ in steps] != list(range(len(steps))) or not steps:
        raise FactNotFound(f"MaxCauldronQTY: the fixed requirements are not numbered 0, 1, ...: {steps}")
    formula = _one(
        r":1\+Math\.pow\(" + NUMBER + r"\*\(c\.asNumber\(" + UNLOCKED + r"\)-" + NUMBER + r"\)," + NUMBER
        + r"\)\*Math\.pow\(" + NUMBER + r",c\.asNumber\(" + UNLOCKED + r"\)-" + NUMBER + r"\)$",
        chain, "MaxCauldronQTY's formula",
    )
    if formula[1] != formula[4]:
        raise FactNotFound("MaxCauldronQTY: the formula shifts its two terms by different counts")
    liquid = _one(
        r'"VialCosts"==e\)return 0==i\?a\.engine\.getGameAttribute\("CustomLists"\)\.h\.AlchemyVialQTYreq\[[^:]*:'
        + NUMBER + r"\*\(",
        text, "VialCosts",
    )
    most = _one(r'(\d+)>c\.asNumber\(a\.engine\.getGameAttribute\("CauldronInfo"\)\[4\]\[0\|this\._DN4\]\)',
                text, "the vial's max level")
    dice = _one(r"_VialRNG=c\.randomInt\(1," + NUMBER + r"\)", text, "the vial roll")
    against = _one(r"Math\.round\(" + NUMBER + "-" + PCT, text, "the vial roll's target")
    if float(dice[0]) != float(against[0]):
        raise FactNotFound(f"the vial roll is 1 to {dice[0]} but its target counts from {against[0]}")
    return {
        "unlock_fixed": [float(value) for _, value in steps],
        "unlock_scale": float(formula[0]),
        "unlock_shift": float(formula[1]),
        "unlock_power": float(formula[2]),
        "unlock_growth": float(formula[3]),
        "vial_liquid_per_level": float(liquid[0]),
        "vial_dice": float(dice[0]),
        "vial_max_level": float(most[0]),
    }


ALCHEMY_RULES = Fact(
    name="alchemy_rules",
    at=WHOLE_FILE,
    about="what a cauldron's next bubble needs, a vial's liquid per level and max level, and the vial roll",
    read=read_alchemy_rules,
    gives=AlchemyRules,
    publish=OneRow("alchemy", category="Worlds/2"),
)
