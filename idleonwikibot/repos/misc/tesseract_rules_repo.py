"""The Tesseract's code-held rules, read out of the game's code."""

from __future__ import annotations

from idleonwikibot.models.misc.tesseract_rules import TesseractRules
from idleonwikibot.repos.base import Repository

#: What the record is filed under inside the section.
FACT = "tesseract_rules"

#: The one row: the screen has one set of rules.
ONLY = "tesseract"

#: The `NinjaInfo` entry listing the scenes that give no arcane energy.
NO_ENERGY = 40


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

    sections = ("_customblocks", "NinjaInfo")
    columns_from = "_customblocks"
    category = "Misc"

    def build(self) -> None:
        if not self.sections_present():
            return
        found = self.section("_customblocks").get(FACT)
        if found is None:
            self.version.problem(f"{FACT} is not in _customblocks; the Tesseract's rules were not read")
            return
        barred = self.section("NinjaInfo")
        maps = [str(one) for one in barred[NO_ENERGY]] if len(barred) > NO_ENERGY else []
        if not maps:
            self.version.problem(f"NinjaInfo has no entry {NO_ENERGY}; no map is barred")
        self.add(ONLY, TesseractRules(**found, maps_without_arcane_energy=maps))
