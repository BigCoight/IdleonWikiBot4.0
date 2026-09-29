"""JadeUpgrade."""

from __future__ import annotations

from idleonwikibot.models.world6.jade_emporium_upgrade import JadeEmporiumUpgrade
from idleonwikibot.repos.base import Repository


class JadeEmporiumUpgradeRepo(Repository[JadeEmporiumUpgrade]):
    sections = ("JadeUpg",)
    category = "Worlds/6"

    def build(self) -> None:
        for index, raw in enumerate(self.section()):
            try:
                row = JadeEmporiumUpgrade.from_row(raw)
            except ValueError as error:
                self.version.problem(f"JadeUpg row {index}: {error}")
                continue
            self.add(str(row.name), row)
