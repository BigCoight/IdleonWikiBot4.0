"""SeedInfo."""

from __future__ import annotations

from idleonwikibot.models.world_6.farming.farming_seed import FarmingSeed
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import Section
from idleonwikibot.repos._core.places import Place


class FarmingSeedRepo(Repository[FarmingSeed]):
    rows = Section(FarmingSeed, "SeedInfo")
    place = Place("Farming")

    def build(self) -> None:
        self.add_rows(self.rows, key="name")
