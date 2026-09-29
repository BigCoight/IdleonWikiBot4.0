"""Titans."""

from __future__ import annotations

from idleonwikibot.models.misc.compass_titan import CompassTitan
from idleonwikibot.repos.base import Repository


class CompassTitanRepo(Repository[CompassTitan]):
    sections = ("Titans",)
    category = "Enemies"

    def build(self) -> None:
        for index, row in enumerate(self.section()):
            try:
                titan = CompassTitan.from_row(row)
            except (ValueError, IndexError) as error:
                self.version.problem(f"Titans row {index}: {error}")
                continue
            self.add(titan.monster, titan)
