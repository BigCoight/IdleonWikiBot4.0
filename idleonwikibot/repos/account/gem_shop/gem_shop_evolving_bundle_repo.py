"""Every row of `EvolvingBundles`."""

from __future__ import annotations

from idleonwikibot.models.account.gem_shop.gem_shop_evolving_bundle import (
    GemShopEvolvingBundle,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place


class GemShopEvolvingBundleRepo(Repository[GemShopEvolvingBundle]):
    sections = ("EvolvingBundles",)
    place = Place("Gem Shop")

    def build(self) -> None:
        for index, raw in enumerate(self.section()):
            try:
                row = GemShopEvolvingBundle.from_row(raw)
            except ValueError as error:
                self.version.problem(f"EvolvingBundles row {index}: {error}")
                continue
            self.add(str(row.code), row)
