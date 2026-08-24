"""CaptainBonus."""

from __future__ import annotations

from models.world5.captain_bonus import CaptainBonus
from repos.base import Repository


class CaptainBonusRepo(Repository[CaptainBonus]):
    sections = ("CaptainBonuses",)
    category = "Worlds/5"

    def build(self) -> None:
        for index, raw in enumerate(self.section()):
            try:
                row = CaptainBonus.from_row(raw)
            except ValueError as error:
                self.version.problem(f"CaptainBonuses row {index}: {error}")
                continue
            self.add(f"{index}", row)
