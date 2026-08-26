"""DivinityStyle."""

from __future__ import annotations

from idleonwikibot.models.world5.divinity_style import DivinityStyle
from idleonwikibot.repos.base import Repository


class DivinityStyleRepo(Repository[DivinityStyle]):
    sections = ("DivStyle",)
    category = "Worlds/5"

    def build(self) -> None:
        for index, raw in enumerate(self.section()):
            try:
                row = DivinityStyle.from_row(raw)
            except ValueError as error:
                self.version.problem(f"DivStyle row {index}: {error}")
                continue
            self.add(str(row.name), row)
