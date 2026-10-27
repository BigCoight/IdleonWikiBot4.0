"""Bribe."""

from __future__ import annotations

from idleonwikibot.models.world_1.bribes.bribe import Bribe
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place


class BribeRepo(Repository[Bribe]):
    sections = ("BribeDescriptions",)
    place = Place("Bribes")

    def build(self) -> None:
        for index, raw in enumerate(self.section()):
            try:
                row = Bribe.from_row(raw)
            except ValueError as error:
                self.version.problem(f"BribeDescriptions row {index}: {error}")
                continue
            self.add(str(row.name), row)
