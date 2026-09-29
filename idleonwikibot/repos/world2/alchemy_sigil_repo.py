"""Sigil."""

from __future__ import annotations

from idleonwikibot.models.world2.alchemy_sigil import AlchemySigil
from idleonwikibot.repos.base import Repository


class AlchemySigilRepo(Repository[AlchemySigil]):
    sections = ("SigilDesc",)
    category = "Worlds/2"

    def build(self) -> None:
        for index, raw in enumerate(self.section()):
            try:
                row = AlchemySigil.from_row(raw)
            except ValueError as error:
                self.version.problem(f"SigilDesc row {index}: {error}")
                continue
            self.add(str(row.name), row)
