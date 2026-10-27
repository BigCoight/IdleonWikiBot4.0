"""The common block carried by every item definition."""

from __future__ import annotations

from idleonwikibot.core.extract.shims import REGISTERED_BY
from idleonwikibot.models.items.item_detail import ItemDetail
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.names import NameSource
from idleonwikibot.repos._core.places import Place

#: Item definitions are split across numbered modules, and the game keeps adding
#: them: there is no `ItemDefinitions1`, and 1.19 introduced a sixth. A
#: hardcoded count over suffixes "" and 1-5 reads one empty section and misses
#: the new module entirely. **Discovered by prefix**, so the count is never
#: wrong.
ITEM_SECTION_PREFIX = "scripts.ItemDefinitions"


class ItemDetailRepo(Repository[ItemDetail]):
    """The common block of every item, keyed by internal name.

    The keyed case: several sections, each a dictionary of item name to nested
    definition blocks.

    **One of three repositories over the same 2,461 items, and the narrowest.**
    `SpecificItemRepo` reads the whole definition and builds one of twenty models
    from it; `ItemRepo` joins each item to its recipe, its sources, its set and
    its slab position. All three key by the internal name, so a reader after
    everything known about one item opens all three.

    **Where this and `SpecificItemRepo` disagree, the specific one is the better
    answer, and the difference is not a fault to reconcile here.** They differ on
    ``display_name`` in 280 rows and on ``Type`` in 128. Every one of the 280 is a
    card: this repository publishes what the common block holds, which for a card
    is the game's own ``DONTFILL`` marker, and the specific one resolves the real
    card name through the repository that owns that rule. The 128 are narrower
    types -- ``Combat Stamp`` where this says ``Stamp``. This is the item
    *table*, published as the game ships it.
    """

    section_prefix = ITEM_SECTION_PREFIX
    place = Place("Items")
    #: Keyed by item internal names, and `names_from` is unset because this is the
    #: table those names are resolved *from*: asking it to resolve its own would be
    #: circular.
    keys_are = NameSource.ITEM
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

        Raises rather than returning ``""`` for a missing item: a warning and an
        empty string put a broken reference on the page as blank text.
        """
        return self.require(internal_name).display_name
