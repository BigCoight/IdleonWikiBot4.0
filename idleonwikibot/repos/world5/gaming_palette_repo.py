"""GamingPalette."""

from __future__ import annotations

from idleonwikibot.models.world5.gaming_palette import GamingPalette
from idleonwikibot.repos.base import Repository


class GamingPaletteRepo(Repository[GamingPalette]):
    sections = ("GamingPalette",)
    category = "Worlds/5"

    def build(self) -> None:
        for index, raw in enumerate(self.section()):
            try:
                row = GamingPalette.from_row(raw)
            except ValueError as error:
                self.version.problem(f"GamingPalette row {index}: {error}")
                continue
            self.add(str(row.name), row)
