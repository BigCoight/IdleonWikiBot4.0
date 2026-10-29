"""Refinery cycle costs."""

from __future__ import annotations

from idleonwikibot.models._core.common.component import component_for
from idleonwikibot.models._core.plain_values import Texts
from idleonwikibot.models.world_3.construction.refinery_cost import RefineryCost
from idleonwikibot.overrides.constants import section_column
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import Section
from idleonwikibot.repos._core.names import NameSource
from idleonwikibot.repos._core.places import Place

#: Columns 0-5 are item names; the quantity for column N is at N + OFFSET.
SLOTS = section_column(6)
OFFSET = section_column(6)
NAME_COLUMN = section_column(12)
EMPTY = "Blank"


class RefineryCostRepo(Repository[RefineryCost]):
    refineries = Section(Texts, "RefineryInfo")
    place = Place("Construction")
    names_from = NameSource.ITEM

    def build(self) -> None:
        for index, refinery in self.refineries.items():
            row = refinery.values
            if len(row) <= NAME_COLUMN:
                self.version.problem(
                    f"RefineryInfo row {index}: {len(row)} columns, expected at "
                    f"least {NAME_COLUMN + 1}"
                )
                continue
            cost = [
                component_for(row[slot], row[slot + OFFSET])
                for slot in range(SLOTS)
                if row[slot] != EMPTY
            ]
            entry = RefineryCost(name=row[NAME_COLUMN], cost=cost)
            self.add(entry.name, entry)
