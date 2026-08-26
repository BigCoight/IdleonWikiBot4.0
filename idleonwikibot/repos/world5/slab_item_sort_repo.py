"""The order the Picture Book lists items in."""

from __future__ import annotations

from idleonwikibot.models.world5.slab_item import SlabItem
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.names import NameSource


class SlabItemSortRepo(Repository[SlabItem]):
    """Every item the slab knows, in the order it shows them.

    The section is a bare list of internal names, so an entry's position *is* its
    content: 1,925 names, all distinct on 1.20a. They go in with a plain `add`,
    so a repeat the game introduces later is reported by the base class rather
    than quietly kept or quietly dropped.

    3.0 guarded the same insert with `if cls.contains(line[0])`, which tests the
    item's *first character* -- `line` is the name, not a row -- so its guard
    asked whether some item beginning with `C` had been seen. It never mattered,
    because the list has no repeats to guard against.
    """

    sections = ("SlabItemSort",)
    category = "Worlds/5"
    names_from = NameSource.ITEM

    def build(self) -> None:
        for order, name in enumerate(self.section()):
            self.add(str(name), SlabItem(order=order, internal_name=str(name)))
