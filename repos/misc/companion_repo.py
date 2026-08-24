"""Companion."""

from __future__ import annotations

from models.misc.companion import Companion
from repos.base import Repository


class CompanionRepo(Repository[Companion]):
    sections = ("CompanionDB",)
    category = "Misc"

    def build(self) -> None:
        for index, raw in enumerate(self.section()):
            try:
                row = Companion.from_row(raw)
            except ValueError as error:
                self.version.problem(f"CompanionDB row {index}: {error}")
                continue
            self.add(str(row.id), row)
