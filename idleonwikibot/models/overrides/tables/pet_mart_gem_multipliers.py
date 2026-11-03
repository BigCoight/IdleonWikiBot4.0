"""The rows of ``overrides/tables/pet_mart_gem_multipliers``, typed."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.override_row import OverrideFile, OverrideRow


class PetMartGemPeriod(OverrideRow):
    """A row of ``[[period]]``: shop days ``first`` to ``last``, both included, at ``multiplier``."""

    first: int
    last: int
    multiplier: float


class PetMartGemMultipliersFile(OverrideFile):
    """``overrides/tables/pet_mart_gem_multipliers``."""

    stem: ClassVar[str] = "pet_mart_gem_multipliers"

    period: list[PetMartGemPeriod] = []
