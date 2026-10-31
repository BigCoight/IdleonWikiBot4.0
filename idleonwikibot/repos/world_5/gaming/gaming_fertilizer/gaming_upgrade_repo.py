"""GamingUpgrade."""

from __future__ import annotations

from idleonwikibot.models.world_5.gaming.gaming_fertilizer.gaming_upgrade import (
    GamingUpgrade,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.section import Section


class GamingUpgradeRepo(Repository[GamingUpgrade]):
    rows = Section(GamingUpgrade, "GamingUpgrades")
    place = Place("Gaming", "Gaming Fertilizer")
    row_key = "name"
