"""The rules behind the Tesseract upgrades whose text the screen fills from code.

Four ``_customBlock_ArcaneType`` branches and one screen expression::

    "PrismaBubDropChance": 1/(1e3*Math.pow(1.27, bubbles found)) * ...
    "PrismaBonusMult":     Math.min(4, 2 + ArcaneUpgBonus(45) + ...)
    "CrystalChargeReq":    Math.ceil(Math.max(50, 200 - (Math.min(100, ArcaneUpgBonus(13)) + ...)))
    "TenteyeclePCT":       Math.min(ArcaneUpgBonus(7), GetTalentNumber(1, 483))
    screen, upgrade 40:    Math.round(100*(1.1 + ArcaneUpgBonus(40)/100))/100

so the Prisma Bubble's chance is ``1 in prisma_base``, each bubble found
``prisma_growth`` times rarer; Prisma Bubbles' multiplier is ``prisma_mult_base``
plus the bonus, at most ``prisma_mult_cap``; an Arcane Crystal takes
``charge_start`` kills less the bonus (at most ``charge_bonus_cap``), never
fewer than ``charge_floor``; Tenteyecle's chance is capped by talent
``tenteyecle_talent``; and Seraph Cosmos's multiplier is ``cosmos_base`` plus
the bonus.
"""

from __future__ import annotations

import re

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import branch_value, text_of
from idleonwikibot.core.extract.facts import Block, Fact, FactNotFound, Record
from idleonwikibot.models.base import Model

NUMBER = r"(\d+(?:\.\d+)?(?:e\d+)?|\.\d+)"


def _read(pattern: str, text: str, what: str) -> tuple[float, ...]:
    found = re.findall(pattern, text)
    if len(found) != 1:
        raise FactNotFound(f"{what}: {len(found)} matches of its rule")
    one = found[0] if isinstance(found[0], tuple) else (found[0],)
    return tuple(float(value) for value in one)


def read_tesseract_rules(root: Node, source: bytes) -> Record:
    """The constants above, by name.

    Raises:
        FactNotFound: If a branch is missing or its expression is not the shape above.
    """

    def branch(key: str) -> str:
        return text_of(branch_value(root, source, key), source)

    prisma = _read(r"1/\(" + NUMBER + r"\*Math\.pow\(" + NUMBER + ",", branch("PrismaBubDropChance"),
                   "PrismaBubDropChance")
    mult = _read(r"^Math\.min\(" + NUMBER + "," + NUMBER + r"\+", branch("PrismaBonusMult"), "PrismaBonusMult")
    charge = _read(
        r"Math\.max\(" + NUMBER + "," + NUMBER + r"-\(Math\.min\(" + NUMBER + ",",
        branch("CrystalChargeReq"),
        "CrystalChargeReq",
    )
    talent = _read(r"GetTalentNumber\(1," + NUMBER + r"\)", branch("TenteyeclePCT").split(":")[0],
                   "TenteyeclePCT")
    # The screen's fill is outside the block: read from the whole file, where
    # every copy of it must give one constant.
    top = root
    while top.parent is not None:
        top = top.parent
    fills = set(re.findall(r"100\*\(" + NUMBER + r"\+m\._customBlock_ArcaneType\(\"ArcaneUpgBonus\",40,0\)/100\)",
                           text_of(top, source)))
    if len(fills) != 1:
        raise FactNotFound(f"the Astrology Cultism fill: constants {sorted(fills)}")
    cosmos = (float(fills.pop()),)
    return {
        "prisma_base": prisma[0],
        "prisma_growth": prisma[1],
        "prisma_mult_cap": mult[0],
        "prisma_mult_base": mult[1],
        "charge_floor": charge[0],
        "charge_start": charge[1],
        "charge_bonus_cap": charge[2],
        "tenteyecle_talent": int(talent[0]),
        "cosmos_base": cosmos[0],
    }


class TesseractRulesRecord(Model):
    """The ``tesseract_rules`` record."""

    prisma_base: float
    prisma_growth: float
    prisma_mult_cap: float
    prisma_mult_base: float
    charge_floor: float
    charge_start: float
    charge_bonus_cap: float
    tenteyecle_talent: int
    cosmos_base: float


TESSERACT_RULES = Fact(
    name="tesseract_rules",
    at=Block("ArcaneType"),
    about="the rules the Tesseract screen fills five upgrade texts from",
    read=read_tesseract_rules,
    gives=TesseractRulesRecord,
)
