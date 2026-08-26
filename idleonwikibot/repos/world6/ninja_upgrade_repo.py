"""NinjaUpgrade."""

from __future__ import annotations

from idleonwikibot.models.world6.ninja_upgrade import NinjaUpgrade
from idleonwikibot.repos.base import Repository


class NinjaUpgradeRepo(Repository[NinjaUpgrade]):
    sections = ("NinjaUpg",)
    category = "Worlds/6"

    def build(self) -> None:
        for index, raw in enumerate(self.section()):
            try:
                row = NinjaUpgrade.from_row(raw)
            except ValueError as error:
                self.version.problem(f"NinjaUpg row {index}: {error}")
                continue
            self.add(str(row.name), row)
