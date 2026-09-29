"""LegendTalent."""

from __future__ import annotations

from idleonwikibot.models.world7.legend_talent import LegendTalent
from idleonwikibot.repos.base import Repository

#: The `Spelunky` entry listing the talents in the screen's order, by index.
ORDER = 26


class LegendTalentRepo(Repository[LegendTalent]):
    """`LegendTalents`, keyed by name, each with its place on the screen (`Spelunky[26]`)."""

    sections = ("LegendTalents", "Spelunky")
    #: The talents are `LegendTalents` rows; `Spelunky` gives only their positions.
    columns_from = "LegendTalents"
    category = "Worlds/7"

    def build(self) -> None:
        spelunky = self.section("Spelunky")
        order = [str(one) for one in spelunky[ORDER]] if len(spelunky) > ORDER else []
        for index, raw in enumerate(self.section("LegendTalents")):
            try:
                row = LegendTalent.from_row(
                    raw, position=order.index(str(index)) if str(index) in order else None
                )
            except ValueError as error:
                self.version.problem(f"LegendTalents row {index}: {error}")
                continue
            self.add(str(row.name), row)
