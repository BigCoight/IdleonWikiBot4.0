"""Titans."""

from __future__ import annotations

from idleonwikibot.models.misc.titan import Titan
from idleonwikibot.repos.base import Repository


class TitanRepo(Repository[Titan]):
    sections = ("Titans",)
    category = "Enemies"

    def build(self) -> None:
        for index, row in enumerate(self.section()):
            try:
                titan = Titan.from_row(row)
            except (ValueError, IndexError) as error:
                self.version.problem(f"Titans row {index}: {error}")
                continue
            self.add(titan.monster, titan)
