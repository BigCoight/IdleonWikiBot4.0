"""Feather."""

from __future__ import annotations

from idleonwikibot.models.world_1.orion.orion_feather import OrionFeather
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place


class OrionFeatherRepo(Repository[OrionFeather]):
    sections = ("Owlz",)
    place = Place("Orion")

    def build(self) -> None:
        for index, raw in enumerate(self.section()):
            try:
                row = OrionFeather.from_row(raw)
            except ValueError as error:
                self.version.problem(f"Owlz row {index}: {error}")
                continue
            self.add(str(row.name), row)
