"""The gem shop."""

from __future__ import annotations

from idleonwikibot.models.misc.gem_shop_item import GemShopItem
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.names import NameSource
from idleonwikibot.repos.overrides import load


class GemShopRepo(Repository[GemShopItem]):
    """`MTXinfo`, keyed by the shop's own name for the purchase.

    Three groups of six lists. Which section a purchase belongs to is its place
    in that grid, so the names are positional and live in
    `overrides/gem_shop.toml`; a slot the game ships but the interface does not
    name leaves the section empty rather than reading `Blank`, which is what 3.0
    published for the four unused slots of the first group.
    """

    sections = ("MTXinfo",)
    category = "Misc"
    names_from = NameSource.ITEM

    def build(self) -> None:
        sections = {
            int(one["group"]): [str(name) for name in one["names"]]
            for one in load("gem_shop").get("section", [])
        }
        for group, lists in enumerate(self.section()):
            names = sections.get(group, [])
            for position, entries in enumerate(lists):
                label = names[position] if position < len(names) else ""
                for index, row in enumerate(entries):
                    try:
                        item = GemShopItem.from_row(row, section=label)
                    except ValueError as error:
                        self.version.problem(
                            f"MTXinfo[{group}][{position}] row {index}: {error}"
                        )
                        continue
                    self.add(str(item.shop_name), item)
