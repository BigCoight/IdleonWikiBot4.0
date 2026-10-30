"""The gem shop."""

from __future__ import annotations

from idleonwikibot.models._core.plain_values import TextRows
from idleonwikibot.models.account.gem_shop.gem_shop_item import GemShopItem
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import GroupedSection
from idleonwikibot.repos._core.overrides import is_placeholder, load
from idleonwikibot.repos._core.places import Place


class GemShopItemRepo(Repository[GemShopItem]):
    """`MTXinfo`, keyed by where the shop draws the purchase: `<tab>/<section>/<slot>`.

    **The shop's own names are not a key.** Two purchases can share one --
    `INSTA OPERATION` is sold twice in one section, at 1 gem and at 200 -- and a
    name key keeps the first and drops the other from every consumer of the
    keyed view. A place in the grid is unique by construction. A list
    `gem_shop.toml` leaves unnamed is keyed by its 1-based place in the tab, and
    a group with no tab by its 1-based group number. What the purchase is called
    is `shop_name`, never the key.

    Three groups of six lists of eight slots, 144 in all. Which section a
    purchase belongs to is its place in that grid, so the names are positional
    and live in `overrides/tables/gem_shop.toml`; a list the file does not name
    leaves the section empty.

    **Every slot is kept, sold or not.** 35 of the 144 are not purchases -- 33
    shipped filled in with `NAME_OF_ITEM`, and two more carrying a name and a
    price but no item -- and `GemShopItem.sold` says which. They are still
    rows: a consumer that indexes the shop by position needs the grid whole,
    and the TypeScript export is one. What drops them is whatever is publishing
    a page for a reader; `subjects/gemshop.gem_shop_rows` does.

    Built in the grid's own order, so what this holds is the order the shop
    draws.
    """

    grid = GroupedSection(TextRows, "MTXinfo")
    place = Place("Gem Shop")

    def build(self) -> None:
        declared = load("gem_shop").get("section", [])
        sections = {
            int(one["group"]): [str(name) for name in one["names"]] for one in declared
        }
        tabs = {int(one["group"]): str(one.get("tab", "")) for one in declared}
        for held in self.grid:
            group = held.position
            names = sections.get(group, [])
            tab = tabs.get(group, "")
            for position, entries in held.rows.items():
                label = names[position] if position < len(names) else ""
                for index, row in enumerate(entries.values):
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
                    self.add(
                        f"{tab or group + 1}/{label or position + 1}/{index + 1}", item
                    )

    def is_placeholder(self, key: str, value: GemShopItem) -> bool:
        """Whether a slot is the shop's padding, which the key cannot say.

        The key is a place in the grid and every place is one; `NAME OF ITEM` is
        in the purchase's name.
        """
        return is_placeholder(str(value.shop_name))
