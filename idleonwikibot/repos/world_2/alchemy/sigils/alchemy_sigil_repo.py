"""Sigil."""

from __future__ import annotations

from idleonwikibot.models.world_2.alchemy.sigils.alchemy_sigil import AlchemySigil
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place


class AlchemySigilRepo(Repository[AlchemySigil]):
    sections = ("SigilDesc",)
    place = Place("Alchemy", "Sigils")

    def build(self) -> None:
        for index, raw in enumerate(self.section()):
            try:
                row = AlchemySigil.from_row(raw)
            except ValueError as error:
                self.version.problem(f"SigilDesc row {index}: {error}")
                continue
            self.add(str(row.name), row)
