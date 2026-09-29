"""Upgrade."""

from __future__ import annotations

from idleonwikibot.models.world7.spelunking.upgrade import SpelunkingUpgrade
from idleonwikibot.repos.base import Repository


class SpelunkingUpgradeRepo(Repository[SpelunkingUpgrade]):
    sections = ("SpelunkUpg",)
    category = "Worlds/7"

    def build(self) -> None:
        for index, raw in enumerate(self.section()):
            try:
                row = SpelunkingUpgrade.from_row(raw)
            except ValueError as error:
                self.version.problem(f"SpelunkUpg row {index}: {error}")
                continue
            self.add(str(row.name), row)
