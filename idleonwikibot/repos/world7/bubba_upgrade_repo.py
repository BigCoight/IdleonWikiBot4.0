"""BubbaUpgrade."""

from __future__ import annotations

from idleonwikibot.models.world7.bubba_upgrade import BubbaUpgrade
from idleonwikibot.repos.base import Repository


class BubbaUpgradeRepo(Repository[BubbaUpgrade]):
    sections = ("BubbaUpg",)
    category = "Worlds/7"

    def build(self) -> None:
        for index, raw in enumerate(self.section()):
            try:
                row = BubbaUpgrade.from_row(raw)
            except ValueError as error:
                self.version.problem(f"BubbaUpg row {index}: {error}")
                continue
            self.add(str(row.name), row)
