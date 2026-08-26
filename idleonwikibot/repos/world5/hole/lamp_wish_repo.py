"""LampWish."""

from __future__ import annotations

from idleonwikibot.models.world5.hole.lamp_wish import LampWish
from idleonwikibot.repos.base import Repository


class LampWishRepo(Repository[LampWish]):
    sections = ("LampWishes",)
    category = "Worlds/5/Hole"

    def build(self) -> None:
        for index, raw in enumerate(self.section()):
            try:
                row = LampWish.from_row(raw)
            except ValueError as error:
                self.version.problem(f"LampWishes row {index}: {error}")
                continue
            self.add(str(row.name), row)
