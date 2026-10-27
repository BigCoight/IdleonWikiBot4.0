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

from typing import Any

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, Record
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.holes import Int, Number
from idleonwikibot.facts.shapes.pieces import Pieces, Same
from idleonwikibot.models._core.base import Model


def _record(holes: dict[str, Any]) -> Record:
    return {name: value if name == "tenteyecle_talent" else float(value) for name, value in holes.items()}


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


#: The rules are branches of ``_customBlock_ArcaneType``; the Astrology Cultism
#: fill is on the Tesseract screen, where every copy must give one constant.
TESSERACT_RULES = Fact(
    name="tesseract_rules",
    at=WHOLE_FILE,
    about="the rules the Tesseract screen fills five upgrade texts from",
    read=Pieces(
        anchor=(Literal("PrismaBubDropChance"), Literal("Arcane_")),
        pieces=(
            "1 / (pow($prisma_growth, $_) * $prisma_base)",
            'min($prisma_mult_cap, (ArcaneType("ArcaneUpgBonus", 45, 0) + $$$) / 100 + $prisma_mult_base)',
            'ceil(max($charge_floor, $charge_start - (min($charge_bonus_cap, ArcaneType("ArcaneUpgBonus", 13, 0)) + $$$)))',
            'min(ArcaneType("ArcaneUpgBonus", 7, 0), GetTalentNumber(1, $tenteyecle_talent))',
            Same('100 * ($cosmos_base + ArcaneType("ArcaneUpgBonus", 40, 0) / 100)'),
        ),
        holes={
            "prisma_base": Number(0, 1e9), "prisma_growth": Number(0, 100), "prisma_mult_cap": Number(0, 1000),
            "prisma_mult_base": Number(0, 1000), "charge_floor": Number(0, 1e6), "charge_start": Number(0, 1e6),
            "charge_bonus_cap": Number(0, 1e6), "tenteyecle_talent": Int(0, 10_000), "cosmos_base": Number(0, 1e6),
        },
        record=_record,
    ),
    gives=TesseractRulesRecord,
)
