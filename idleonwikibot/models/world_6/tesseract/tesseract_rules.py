"""The rules the Tesseract screen fills five upgrade texts from."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, Numeric


class TesseractRules(Model):
    """Constants of ``_customBlock_ArcaneType`` and the Tesseract screen (``facts.world_6.tesseract.tesseract_rules``).

    The Prisma Bubble drops 1 in ``prisma_base``, each bubble found
    ``prisma_growth`` times rarer; Prisma Bubbles multiply by
    ``prisma_mult_base`` plus the upgrade's bonus, at most ``prisma_mult_cap``;
    an Arcane Crystal charges in ``charge_start`` kills less the bonus (counted
    to ``charge_bonus_cap``), never fewer than ``charge_floor``; Tenteyecle's
    chance is capped by talent ``tenteyecle_talent``; Seraph Cosmos multiplies
    by ``cosmos_base`` plus the bonus.
    """

    prisma_base: Numeric
    prisma_growth: Numeric
    prisma_mult_base: Numeric
    prisma_mult_cap: Numeric
    charge_start: Numeric
    charge_floor: Numeric
    charge_bonus_cap: Numeric
    tenteyecle_talent: Count
    cosmos_base: Numeric
    #: The maps, by internal scene name, where kills give no arcane energy:
    #: the game shows "no arcane energy here" on a scene `NinjaInfo[40]` lists.
    maps_without_arcane_energy: list[str] = []

    def render(self) -> str:
        return f"prisma 1 in {self.prisma_base}"
