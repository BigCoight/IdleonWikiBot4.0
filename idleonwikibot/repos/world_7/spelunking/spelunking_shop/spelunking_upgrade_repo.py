"""Upgrade."""

from __future__ import annotations

from idleonwikibot.models.world_7.spelunking.spelunking_shop.upgrade import (
    SpelunkingUpgrade,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place


class SpelunkingUpgradeRepo(Repository[SpelunkingUpgrade]):
    sections = ("SpelunkUpg",)
    place = Place("Spelunking", "Spelunking Shop")

    def build(self) -> None:
        for index, raw in enumerate(self.section()):
            try:
                row = SpelunkingUpgrade.from_row(raw)
            except ValueError as error:
                self.version.problem(f"SpelunkUpg row {index}: {error}")
                continue
            self.add(str(row.name), row)
