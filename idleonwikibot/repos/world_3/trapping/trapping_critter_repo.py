"""The trapping critters."""

from __future__ import annotations

from idleonwikibot.models.world_3.trapping.trapping_critter import TrappingCritter
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.names import NameSource
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.section import Section


class TrappingCritterRepo(Repository[TrappingCritter]):
    """`TrappingInfo`, keyed by the critter's internal name."""

    rows = Section(TrappingCritter, "TrappingInfo")
    place = Place("Trapping")
    names_from = NameSource.ITEM

    def build(self) -> None:
        for critter in self.rows.values():
            self.add(str(critter.internal_name), critter)
