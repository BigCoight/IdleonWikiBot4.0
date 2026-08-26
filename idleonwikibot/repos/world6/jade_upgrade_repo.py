"""JadeUpgrade."""

from __future__ import annotations

from idleonwikibot.models.world6.jade_upgrade import JadeUpgrade
from idleonwikibot.repos.base import Repository


class JadeUpgradeRepo(Repository[JadeUpgrade]):
    sections = ("JadeUpg",)
    category = "Worlds/6"

    def build(self) -> None:
        for index, raw in enumerate(self.section()):
            try:
                row = JadeUpgrade.from_row(raw)
            except ValueError as error:
                self.version.problem(f"JadeUpg row {index}: {error}")
                continue
            self.add(str(row.name), row)
