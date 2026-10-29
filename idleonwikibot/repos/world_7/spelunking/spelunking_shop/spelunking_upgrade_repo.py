"""Upgrade."""

from __future__ import annotations

from idleonwikibot.models.world_7.spelunking.spelunking_shop.upgrade import (
    SpelunkingUpgrade,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import Section
from idleonwikibot.repos._core.places import Place


class SpelunkingUpgradeRepo(Repository[SpelunkingUpgrade]):
    rows = Section(SpelunkingUpgrade, "SpelunkUpg")
    place = Place("Spelunking", "Spelunking Shop")

    def build(self) -> None:
        self.add_rows(self.rows, key="name")
