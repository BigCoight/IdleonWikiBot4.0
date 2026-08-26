"""Bribe."""

from __future__ import annotations

from idleonwikibot.models.world1.bribe import Bribe
from idleonwikibot.repos.base import Repository


class BribeRepo(Repository[Bribe]):
    sections = ("BribeDescriptions",)
    category = "Worlds/1"

    def build(self) -> None:
        for index, raw in enumerate(self.section()):
            try:
                row = Bribe.from_row(raw)
            except ValueError as error:
                self.version.problem(f"BribeDescriptions row {index}: {error}")
                continue
            self.add(str(row.name), row)
