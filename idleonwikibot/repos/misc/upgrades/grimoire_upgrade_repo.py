"""The Grimoire's upgrades."""

from __future__ import annotations

from idleonwikibot.models.misc.tiered_upgrade import (
    GrimoireUpgrade,
    TieredUpgrade,
)
from idleonwikibot.repos.misc.upgrades.base import TieredUpgradeRepo
from idleonwikibot.repos.places import Place


class GrimoireUpgradeRepo(TieredUpgradeRepo):
    """`GrimoireUpg`, the Death Bringer's Wraith-form upgrades."""

    sections = ("GrimoireUpg",)
    place = Place("Grimoire")
    row_model: type[TieredUpgrade] = GrimoireUpgrade
