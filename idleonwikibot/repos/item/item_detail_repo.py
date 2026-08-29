"""The common block carried by every item definition."""

from __future__ import annotations

from idleonwikibot.core.extract.shims import REGISTERED_BY
from idleonwikibot.models.item.item_detail import ItemDetail
from idleonwikibot.repos.base import Repository

#: Item definitions are split across numbered modules, and the game keeps adding
#: them: there is no `ItemDefinitions1`, and 1.19 introduced a sixth. 3.0 hardcoded
#: `numItemSections = 6` over suffixes "" and 1-5, so it always read one empty
#: section and would have missed the new module entirely. Discovering them by
#: prefix means the count is never wrong.
ITEM_SECTION_PREFIX = "scripts.ItemDefinitions"


class ItemDetailRepo(Repository[ItemDetail]):
    """The common block of every item, keyed by internal name.

    The keyed case: several sections, each a dictionary of item name to nested
    definition blocks.
    """

    section_prefix = ITEM_SECTION_PREFIX
    category = "Item"
    # Items are looked up by internal name, not position.
    ts_keyed = True

    def build(self) -> None:
        for section_name in self.resolved_sections():
            for internal_name, definition in self.section(section_name).items():
                common = definition.get("common")
                if common is None:
                    self.version.problem(
                        f"{section_name}: item {internal_name!r} has no 'common' block"
                    )
                    continue
                try:
                    detail = ItemDetail.from_entry(
                        common,
                        internal_name=internal_name,
                        kind=definition.get(REGISTERED_BY, "Item"),
                    )
                except ValueError as error:
                    self.version.problem(f"item {internal_name!r}: {error}")
                    continue
                self.add(internal_name, detail)

    def display_name(self, internal_name: str) -> str:
        """The name the wiki shows for an item.

        3.0 printed a warning and returned ``""`` when an item was missing, so a
        broken reference became empty text on the page. This raises.
        """
        return self.require(internal_name).display_name
