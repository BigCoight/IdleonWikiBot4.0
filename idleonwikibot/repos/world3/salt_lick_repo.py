"""SaltLick."""

from __future__ import annotations

from idleonwikibot.models.world3.salt_lick import SaltLick
from idleonwikibot.repos.base import Repository


class SaltLickRepo(Repository[SaltLick]):
    sections = ("SaltLicks",)
    category = "Worlds/3"

    def build(self) -> None:
        for index, raw in enumerate(self.section()):
            try:
                row = SaltLick.from_row(raw)
            except ValueError as error:
                self.version.problem(f"SaltLicks row {index}: {error}")
                continue
            self.add(str(row.item), row)
