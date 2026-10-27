"""SummonUnit."""

from __future__ import annotations

from idleonwikibot.models.world_6.summoning.summoning_unit import SummoningUnit
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place


class SummoningUnitRepo(Repository[SummoningUnit]):
    sections = ("SummonUnits",)
    place = Place("Summoning")

    def build(self) -> None:
        for index, raw in enumerate(self.section()):
            try:
                row = SummoningUnit.from_row(raw)
            except ValueError as error:
                self.version.problem(f"SummonUnits row {index}: {error}")
                continue
            self.add(f"{index}", row)
