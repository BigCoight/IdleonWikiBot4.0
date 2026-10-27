"""How Farming's land rank upgrades grow, as ``_customBlock_FarmingStuffs("LankRankUpgBonus")`` computes them.

    4==t||9==t||14==t||19==t ? ... * NinjaInfo[36][t] * LV
                             : ... * (1.7 * NinjaInfo[36][t] * LV / (LV + 80))

so the upgrades at ``linear`` grow by their value each level, and the others
follow a curve that reaches ``curve_most`` times their value, half of it at
level ``curve_half``.
"""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.extract.facts import Branch, Fact, Record
from idleonwikibot.facts.shapes.holes import Cases, Number
from idleonwikibot.facts.shapes.pieces import Pieces
from idleonwikibot.models._core.base import Model


def _record(values: dict[str, Any]) -> Record:
    """``{"linear", "curve_most", "curve_half"}``."""
    return {"linear": sorted(values["linear"]), "curve_most": values["most"], "curve_half": values["half"]}


class FarmingRulesRecord(Model):
    """The ``farming_rules`` record."""

    linear: list[int]
    curve_most: float
    curve_half: float


FARMING_RULES = Fact(
    name="farming_rules",
    at=Branch("FarmingStuffs", "LankRankUpgBonus"),
    about="how Farming's land rank upgrades grow with level",
    read=Pieces(
        (
            "$linear ? CustomLists.h.NinjaInfo[36][$_] * FarmRank[2][$_] * $$$ : $_",
            "CustomLists.h.NinjaInfo[36][$_] * FarmRank[2][$_] * $most / (FarmRank[2][$_] + $half) * $$$",
        ),
        holes={"linear": Cases(), "most": Number(0, 1e6), "half": Number(0, 1e9)},
        record=_record,
    ),
    gives=FarmingRulesRecord,
)
