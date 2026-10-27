"""Titans."""

from __future__ import annotations

from idleonwikibot.models.world_6.compass.compass_titan import CompassTitan
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place


class CompassTitanRepo(Repository[CompassTitan]):
    sections = ("Titans",)
    place = Place("Compass")

    def build(self) -> None:
        for index, row in enumerate(self.section()):
            try:
                titan = CompassTitan.from_row(row)
            except (ValueError, IndexError) as error:
                self.version.problem(f"Titans row {index}: {error}")
                continue
            self.add(titan.monster, titan)
