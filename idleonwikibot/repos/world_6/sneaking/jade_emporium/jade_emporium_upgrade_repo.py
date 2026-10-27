"""JadeUpgrade."""

from __future__ import annotations

from idleonwikibot.models.world_6.sneaking.jade_emporium.jade_emporium_upgrade import (
    JadeEmporiumUpgrade,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place


class JadeEmporiumUpgradeRepo(Repository[JadeEmporiumUpgrade]):
    sections = ("JadeUpg",)
    place = Place("Sneaking", "Jade Emporium")

    def build(self) -> None:
        for index, raw in enumerate(self.section()):
            try:
                row = JadeEmporiumUpgrade.from_row(raw)
            except ValueError as error:
                self.version.problem(f"JadeUpg row {index}: {error}")
                continue
            self.add(str(row.name), row)
