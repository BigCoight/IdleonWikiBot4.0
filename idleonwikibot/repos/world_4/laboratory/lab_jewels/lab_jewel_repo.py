"""The lab jewels."""

from __future__ import annotations

from idleonwikibot.models._core.common.component import Component, component_for
from idleonwikibot.models._core.plain_values import Texts
from idleonwikibot.models.world_4.laboratory.lab_jewels.lab_jewel import LabJewel
from idleonwikibot.overrides.constants import section_column
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.section import Section

#: Where the three item-then-quantity cost pairs start, and how many there are.
FIRST_COST = section_column(5)
COST_PAIRS = section_column(3)


class LabJewelRepo(Repository[LabJewel]):
    """`JewelDesc`, keyed by the jewel's name.

    A cost pair whose item is the game's blank is left out rather than carried
    as a component of nothing: a jewel costing two things should not export a
    third empty one.
    """

    jewels = Section(Texts, "JewelDesc")
    place = Place("Laboratory", "Lab Jewels")

    def build(self) -> None:
        for index, entry in self.jewels.items():
            row = entry.values
            costs: list[Component] = []
            for pair in range(COST_PAIRS):
                at = FIRST_COST + pair * 2
                item, quantity = row[at], row[at + 1]
                if item.lower() in {"blank", "_", ""}:
                    continue
                costs.append(component_for(item, quantity))
            try:
                jewel = LabJewel.from_row(row, requirements=costs)
            except ValueError as error:
                self.version.problem(f"JewelDesc row {index}: {error}")
                continue
            self.add(str(jewel.name), jewel)
