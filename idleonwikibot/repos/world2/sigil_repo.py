"""Sigil."""

from __future__ import annotations

from idleonwikibot.models.world2.sigil import Sigil
from idleonwikibot.repos.base import Repository


class SigilRepo(Repository[Sigil]):
    sections = ("SigilDesc",)
    category = "Worlds/2"

    def build(self) -> None:
        for index, raw in enumerate(self.section()):
            try:
                row = Sigil.from_row(raw)
            except ValueError as error:
                self.version.problem(f"SigilDesc row {index}: {error}")
                continue
            self.add(str(row.name), row)
