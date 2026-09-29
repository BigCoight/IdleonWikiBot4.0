"""DreamUpgrade."""

from __future__ import annotations

from idleonwikibot.models.equinox.equinox_upgrade import EquinoxUpgrade
from idleonwikibot.repos.base import Repository


class EquinoxUpgradeRepo(Repository[EquinoxUpgrade]):
    sections = ("DreamUpg",)
    category = "Misc/Equinox"

    def build(self) -> None:
        for index, raw in enumerate(self.section()):
            try:
                row = EquinoxUpgrade.from_row(raw)
            except ValueError as error:
                self.version.problem(f"DreamUpg row {index}: {error}")
                continue
            self.add(f"{index}", row)
