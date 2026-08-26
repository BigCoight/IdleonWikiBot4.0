"""Shrine."""

from __future__ import annotations

from idleonwikibot.models.world3.shrine import Shrine
from idleonwikibot.repos.base import Repository


class ShrineRepo(Repository[Shrine]):
    sections = ("ShrineInfo",)
    category = "Worlds/3"

    def build(self) -> None:
        for index, raw in enumerate(self.section()):
            try:
                row = Shrine.from_row(raw)
            except ValueError as error:
                self.version.problem(f"ShrineInfo row {index}: {error}")
                continue
            self.add(str(row.name), row)
