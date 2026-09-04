"""The gem shop."""

from __future__ import annotations

from idleonwikibot.models.misc.gem_shop_item import GemShopItem
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.overrides import load


class GemShopRepo(Repository[GemShopItem]):
    """`MTXinfo`, keyed by the shop's own name for the purchase.

    Three groups of six lists of eight slots, 144 in all. Which section a
    purchase belongs to is its place in that grid, so the names are positional
    and live in `overrides/tables/gem_shop.toml`; a list the file does not name
    leaves the section empty.

    **Every slot is kept, sold or not.** 35 of the 144 are not purchases -- 33
    shipped filled in with `NAME_OF_ITEM`, and two more carrying a name and a
    price but no item -- and `GemShopItem.sold` says which. They are still
    rows: a consumer that indexes the shop by position needs the grid whole,
    and the TypeScript export is one. What drops them is whatever is publishing
    a page for a reader; `core/wiki/data_pages.gem_shop_rows` does.

    Built in the grid's own order, so what this holds is the order the shop
    draws.
    """

    sections = ("MTXinfo",)
    category = "Misc"

    def build(self) -> None:
        declared = load("gem_shop").get("section", [])
        sections = {
            int(one["group"]): [str(name) for name in one["names"]] for one in declared
        }
        tabs = {int(one["group"]): str(one.get("tab", "")) for one in declared}
        for group, lists in enumerate(self.section()):
            names = sections.get(group, [])
            tab = tabs.get(group, "")
            for position, entries in enumerate(lists):
                label = names[position] if position < len(names) else ""
                for index, row in enumerate(entries):
                    try:
                        item = GemShopItem.from_row(
                            row, tab=tab, section=label, slot=index + 1
                        )
                    except ValueError as error:
                        self.version.problem(
                            f"MTXinfo[{group}][{position}] row {index}: {error}"
                        )
                        continue
                    if not label and item.sold:
                        self.version.problem(
                            f"MTXinfo[{group}][{position}] sells "
                            f"{item.shop_name!r} and gem_shop.toml names no "
                            f"section for it"
                        )
                    self.add(str(item.shop_name), item)
