"""The Tesseract's upgrades."""

from __future__ import annotations

from idleonwikibot.repos.misc.upgrades.base import TieredUpgradeRepo


class TesseractUpgradeRepo(TieredUpgradeRepo):
    """`ArcaneUpg`, the Arcane Cultist's upgrades.

    The section is `ArcaneUpg` where the repository is named for the Tesseract,
    which is what the interface calls the thing the upgrades are bought at. 3.0
    named it the same way.
    """

    sections = ("ArcaneUpg",)
    category = "Misc"
