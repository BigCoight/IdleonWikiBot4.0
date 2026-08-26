"""SkullShop."""

from __future__ import annotations

from idleonwikibot.models.misc.skull_shop import SkullShop
from idleonwikibot.repos.base import Repository


class SkullShopRepo(Repository[SkullShop]):
    sections = ("SkullShopDesc",)
    category = "Misc"

    def build(self) -> None:
        for index, raw in enumerate(self.section()):
            try:
                row = SkullShop.from_row(raw)
            except ValueError as error:
                self.version.problem(f"SkullShopDesc row {index}: {error}")
                continue
            self.add(f"{index}", row)
