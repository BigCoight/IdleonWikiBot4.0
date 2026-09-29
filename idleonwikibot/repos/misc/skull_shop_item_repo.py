"""SkullShop."""

from __future__ import annotations

from idleonwikibot.models.misc.skull_shop_item import SkullShopItem
from idleonwikibot.repos.base import Repository


class SkullShopItemRepo(Repository[SkullShopItem]):
    sections = ("SkullShopDesc",)
    category = "Misc"

    def build(self) -> None:
        for index, raw in enumerate(self.section()):
            try:
                row = SkullShopItem.from_row(raw)
            except ValueError as error:
                self.version.problem(f"SkullShopDesc row {index}: {error}")
                continue
            self.add(f"{index}", row)
