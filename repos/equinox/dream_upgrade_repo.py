"""DreamUpgrade."""

from __future__ import annotations

from models.equinox.dream_upgrade import DreamUpgrade
from repos.base import Repository


class DreamUpgradeRepo(Repository[DreamUpgrade]):
    sections = ("DreamUpg",)
    category = "Misc/Equinox"

    def build(self) -> None:
        for index, raw in enumerate(self.section()):
            try:
                row = DreamUpgrade.from_row(raw)
            except ValueError as error:
                self.version.problem(f"DreamUpg row {index}: {error}")
                continue
            self.add(f"{index}", row)
