"""SeedInfo."""

from __future__ import annotations

from idleonwikibot.models.world_6.farming.farming_seed import FarmingSeed
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place


class FarmingSeedRepo(Repository[FarmingSeed]):
    sections = ("SeedInfo",)
    place = Place("Farming")

    def build(self) -> None:
        for index, raw in enumerate(self.section()):
            try:
                row = FarmingSeed.from_row(raw)
            except ValueError as error:
                self.version.problem(f"SeedInfo row {index}: {error}")
                continue
            self.add(str(row.name), row)
