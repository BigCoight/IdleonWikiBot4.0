"""How Farming's land rank upgrades grow, as ``_customBlock_FarmingStuffs("LankRankUpgBonus")`` computes them.

    4==t||9==t||14==t||19==t ? ... * NinjaInfo[36][t] * LV
                             : ... * (1.7 * NinjaInfo[36][t] * LV / (LV + 80))

so the upgrades at ``linear`` grow by their value each level, and the others
follow a curve that reaches ``curve_most`` times their value, half of it at
level ``curve_half``.
"""

from __future__ import annotations

import re

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import text_of
from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.models.base import Model

NUMBER = r"(\d+(?:\.\d+)?)"
LEVEL = r'c\.asNumber\(a\.engine\.getGameAttribute\("FarmRank"\)\[2\]\[0\|t\]\)'
VALUE = r'c\.asNumber\(a\.engine\.getGameAttribute\("CustomLists"\)\.h\.NinjaInfo\[36\]\[0\|t\]\)'


def read_farming_rules(root: Node, source: bytes) -> Record:
    """``{"linear", "curve_most", "curve_half"}``.

    Raises:
        FactNotFound: If the branch is missing or not the shape above.
    """
    text = text_of(root, source)
    found = set(re.findall(
        r'"LankRankUpgBonus"==e\)return ((?:\d+==t\|\|)*\d+==t)\?[^?:]*' + VALUE + r"\*" + LEVEL + r":[^;]*\("
        + NUMBER + r"\*" + VALUE + r"\*" + LEVEL + r"/\(" + LEVEL + r"\+" + NUMBER + r"\)\);",
        text,
    ))
    if len(found) != 1:
        raise FactNotFound(f"LankRankUpgBonus: {len(found)} rules of the known shape")
    tests, most, half = found.pop()
    return {
        "linear": sorted(int(one) for one in re.findall(r"(\d+)==t", tests)),
        "curve_most": float(most),
        "curve_half": float(half),
    }


class FarmingRulesRecord(Model):
    """The ``farming_rules`` record."""

    linear: list[int]
    curve_most: float
    curve_half: float


FARMING_RULES = Fact(
    name="farming_rules",
    at=WHOLE_FILE,
    about="how Farming's land rank upgrades grow with level",
    read=read_farming_rules,
    gives=FarmingRulesRecord,
)
