"""The Tesseract's code-held rules, read out of the game's code."""

from __future__ import annotations

from idleonwikibot.facts.world_6.tesseract.tesseract_rules import TESSERACT_RULES
from idleonwikibot.models._core.plain_values import Texts
from idleonwikibot.models.world_6.tesseract.tesseract_rules import TesseractRules
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.overrides import section_index
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.section import Section

#: The one row: the screen has one set of rules.
ONLY = "tesseract"

#: The `NinjaInfo` entry listing the scenes that give no arcane energy.
NO_ENERGY = section_index("NinjaInfo", "TesseractRulesNoEnergy")


class TesseractRulesRepo(Repository[TesseractRules]):
    """The Tesseract's constants, from ``_customBlock_ArcaneType`` and its screen:
    one row, ``tesseract``, from the ``tesseract_rules`` code fact.

    ``prisma_base`` and ``prisma_growth`` are the Prisma Bubble's drop odds and
    how much rarer each one found makes the next; ``prisma_mult_base`` and
    ``prisma_mult_cap`` the multiplier Prisma Bubbles give and its cap. An
    Arcane Crystal charges in ``charge_start`` kills less its bonus, counted up
    to ``charge_bonus_cap`` and never below ``charge_floor``. Tenteyecle's chance
    is capped by talent ``tenteyecle_talent``; Seraph Cosmos multiplies by
    ``cosmos_base`` plus its bonus.

    A build extracted before the fact existed holds nothing here.
    """

    sections = ("NinjaInfo",)
    barred_maps = Section(Texts, "NinjaInfo", entry=NO_ENERGY, one=True, optional=True)
    columns_from = "_customblocks"
    place = Place("Tesseract", plumbing=True)

    def build(self) -> None:
        found = self.fact(TESSERACT_RULES)
        if found is None:
            return
        barred = self.barred_maps
        maps = barred.values if barred is not None else []
        if not maps:
            self.version.problem(f"NinjaInfo has no entry {NO_ENERGY}; no map is barred")
        self.add(
            ONLY, TesseractRules(
                prisma_base=found.prisma_base,
                prisma_growth=found.prisma_growth,
                prisma_mult_base=found.prisma_mult_base,
                prisma_mult_cap=found.prisma_mult_cap,
                charge_start=found.charge_start,
                charge_floor=found.charge_floor,
                charge_bonus_cap=found.charge_bonus_cap,
                tenteyecle_talent=found.tenteyecle_talent,
                cosmos_base=found.cosmos_base,
                maps_without_arcane_energy=maps,
            )
        )
