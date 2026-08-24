"""FlurboShop."""

from __future__ import annotations

from models.dungeons.flurbo_shop import FlurboShop
from repos.base import Repository


class FlurboShopRepo(Repository[FlurboShop]):
    sections = ("DungFlurboShop",)
    category = "Dungeon"

    def build(self) -> None:
        for index, raw in enumerate(self.section()):
            try:
                row = FlurboShop.from_row(raw)
            except ValueError as error:
                self.version.problem(f"DungFlurboShop row {index}: {error}")
                continue
            self.add(str(row.int_id), row)
