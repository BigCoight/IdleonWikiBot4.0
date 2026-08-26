"""Feather."""

from __future__ import annotations

from idleonwikibot.models.world1.feather import Feather
from idleonwikibot.repos.base import Repository


class FeatherRepo(Repository[Feather]):
    sections = ("Owlz",)
    category = "Worlds/1"

    def build(self) -> None:
        for index, raw in enumerate(self.section()):
            try:
                row = Feather.from_row(raw)
            except ValueError as error:
                self.version.problem(f"Owlz row {index}: {error}")
                continue
            self.add(str(row.name), row)
