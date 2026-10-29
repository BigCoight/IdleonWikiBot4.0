"""SummonUnit."""

from __future__ import annotations

from idleonwikibot.models.world_6.summoning.summoning_unit import SummoningUnit
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import Section
from idleonwikibot.repos._core.places import Place


class SummoningUnitRepo(Repository[SummoningUnit]):
    rows = Section(SummoningUnit, "SummonUnits")
    place = Place("Summoning")

    def build(self) -> None:
        self.add_rows(self.rows)
