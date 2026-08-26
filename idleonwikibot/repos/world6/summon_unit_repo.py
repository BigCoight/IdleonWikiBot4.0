"""SummonUnit."""

from __future__ import annotations

from idleonwikibot.models.world6.summon_unit import SummonUnit
from idleonwikibot.repos.base import Repository


class SummonUnitRepo(Repository[SummonUnit]):
    sections = ("SummonUnits",)
    category = "Worlds/6"

    def build(self) -> None:
        for index, raw in enumerate(self.section()):
            try:
                row = SummonUnit.from_row(raw)
            except ValueError as error:
                self.version.problem(f"SummonUnits row {index}: {error}")
                continue
            self.add(f"{index}", row)
