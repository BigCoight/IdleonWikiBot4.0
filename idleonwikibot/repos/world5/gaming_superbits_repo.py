"""GamingSuperbits."""

from __future__ import annotations

from idleonwikibot.models.world5.gaming_superbits import GamingSuperbit
from idleonwikibot.repos.base import Repository


class GamingSuperbitsRepo(Repository[GamingSuperbit]):
    sections = ("GamingUpg",)
    category = "Worlds/5"

    def build(self) -> None:
        for index, raw in enumerate(self.section()):
            try:
                row = GamingSuperbit.from_row(raw)
            except ValueError as error:
                self.version.problem(f"GamingUpg row {index}: {error}")
                continue
            self.add(str(row.description), row)
