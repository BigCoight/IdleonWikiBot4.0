"""The trapping critters."""

from __future__ import annotations

from idleonwikibot.models.world_3.trapping.trapping_critter import TrappingCritter
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.names import NameSource
from idleonwikibot.repos._core.places import Place


class TrappingCritterRepo(Repository[TrappingCritter]):
    """`TrappingInfo`, keyed by the critter's internal name."""

    sections = ("TrappingInfo",)
    place = Place("Trapping")
    names_from = NameSource.ITEM

    def build(self) -> None:
        for index, row in enumerate(self.section()):
            try:
                critter = TrappingCritter.from_row(row)
            except ValueError as error:
                self.version.problem(f"TrappingInfo row {index}: {error}")
                continue
            self.add(str(critter.internal_name), critter)
