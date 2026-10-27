"""Lab chips."""

from __future__ import annotations

from idleonwikibot.models._core.common.component import component_for
from idleonwikibot.models.world_4.laboratory.lab_chips.lab_chip import LabChip
from idleonwikibot.overrides.constants import section_column
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place

#: Three (item, quantity) pairs, consecutively from here.
FIRST_REQUIREMENT = section_column(3)
REQUIREMENTS = section_column(3)
EMPTY = "Blank"


class LabChipRepo(Repository[LabChip]):
    sections = ("ChipDesc",)
    place = Place("Laboratory", "Lab Chips")

    def build(self) -> None:
        for index, row in enumerate(self.section()):
            if len(row) < 12:
                self.version.problem(f"ChipDesc row {index}: only {len(row)} columns")
                continue
            requirements = []
            for slot in range(REQUIREMENTS):
                at = FIRST_REQUIREMENT + slot * 2
                if row[at] != EMPTY:
                    requirements.append(component_for(row[at], row[at + 1]))
            try:
                chip = LabChip(
                    name=row[0],
                    bonus=row[1],
                    description=row[2],
                    requirements=requirements,
                    bool1=row[9],
                    stat=row[10],
                    base_value=row[11],
                )
            except ValueError as error:
                self.version.problem(f"ChipDesc row {index}: {error}")
                continue
            self.add(chip.name, chip)
