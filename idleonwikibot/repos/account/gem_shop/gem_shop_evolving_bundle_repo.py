"""Every row of `EvolvingBundles`."""

from __future__ import annotations

from idleonwikibot.models.account.gem_shop.gem_shop_evolving_bundle import (
    GemShopEvolvingBundle,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import Section
from idleonwikibot.repos._core.places import Place


class GemShopEvolvingBundleRepo(Repository[GemShopEvolvingBundle]):
    rows = Section(GemShopEvolvingBundle, "EvolvingBundles")
    place = Place("Gem Shop")

    def build(self) -> None:
        for row in self.rows.values():
            self.add(str(row.code), row)
