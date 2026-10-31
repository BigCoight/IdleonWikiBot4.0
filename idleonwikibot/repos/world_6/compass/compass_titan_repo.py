"""Titans."""

from __future__ import annotations

from idleonwikibot.models.world_6.compass.compass_titan import CompassTitan
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.section import Section


class CompassTitanRepo(Repository[CompassTitan]):
    titans = Section(CompassTitan, "Titans")
    place = Place("Compass")

    def build(self) -> None:
        for titan in self.titans.values():
            self.add(titan.monster, titan)

