"""The Tesseract's upgrades."""

from __future__ import annotations

from idleonwikibot.models._core.tiered_upgrade import (
    TesseractUpgrade,
    TieredUpgrade,
)
from idleonwikibot.repos._core.misc.upgrades.base import TieredUpgradeRepo
from idleonwikibot.repos._core.places import Place


class TesseractUpgradeRepo(TieredUpgradeRepo):
    """`ArcaneUpg`, the Arcane Cultist's upgrades.

    The section is `ArcaneUpg` where the repository is named for the Tesseract,
    which is what the interface calls the thing the upgrades are bought at.
    """

    sections = ("ArcaneUpg",)
    place = Place("Tesseract")
    row_model: type[TieredUpgrade] = TesseractUpgrade
