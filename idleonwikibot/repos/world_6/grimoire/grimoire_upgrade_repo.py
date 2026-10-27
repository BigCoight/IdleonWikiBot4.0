"""The Grimoire's upgrades."""

from __future__ import annotations

from idleonwikibot.models._core.tiered_upgrade import (
    GrimoireUpgrade,
    TieredUpgrade,
)
from idleonwikibot.repos._core.misc.upgrades.base import TieredUpgradeRepo
from idleonwikibot.repos._core.places import Place


class GrimoireUpgradeRepo(TieredUpgradeRepo):
    """`GrimoireUpg`, the Death Bringer's Wraith-form upgrades."""

    sections = ("GrimoireUpg",)
    place = Place("Grimoire")
    row_model: type[TieredUpgrade] = GrimoireUpgrade
