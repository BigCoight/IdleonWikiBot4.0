"""LegendTalent."""

from __future__ import annotations

from idleonwikibot.models.world7.legend_talent import LegendTalent
from idleonwikibot.repos.base import Repository


class LegendTalentRepo(Repository[LegendTalent]):
    sections = ("LegendTalents",)
    category = "Worlds/7"

    def build(self) -> None:
        for index, raw in enumerate(self.section()):
            try:
                row = LegendTalent.from_row(raw)
            except ValueError as error:
                self.version.problem(f"LegendTalents row {index}: {error}")
                continue
            self.add(str(row.name), row)
