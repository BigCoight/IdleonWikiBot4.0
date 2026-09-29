"""FlurboShop."""

from __future__ import annotations

from idleonwikibot.models.dungeons.dungeon_flurbo_shop import DungeonFlurboShop
from idleonwikibot.repos.base import Repository


class DungeonFlurboShopRepo(Repository[DungeonFlurboShop]):
    sections = ("DungFlurboShop",)
    category = "Dungeon"

    def build(self) -> None:
        for index, raw in enumerate(self.section()):
            try:
                row = DungeonFlurboShop.from_row(raw)
            except ValueError as error:
                self.version.problem(f"DungFlurboShop row {index}: {error}")
                continue
            self.add(str(row.int_id), row)
