"""The order the Picture Book lists items in."""

from __future__ import annotations

from idleonwikibot.models._core.plain_values import Texts
from idleonwikibot.models.world_5.the_slab.slab_item import SlabItem
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.names import NameSource
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.section import Section


class SlabItemOrderRepo(Repository[SlabItem]):
    """Every item the slab knows, in the order it shows them.

    The section is a bare list of internal names, so an entry's position *is* its
    content: 1,925 names, all distinct on 1.20a. They go in with a plain `add`,
    so a repeat the game introduces later is reported by the base class rather
    than quietly kept or quietly dropped.

    A guard written `if contains(line[0])` tests the item's *first character* --
    `line` is the name, not a row -- so it asks whether some item beginning with
    `C` has been seen. The list has no repeats to guard against anyway.
    """

    order = Section(Texts, "SlabItemSort", one=True)
    place = Place("The Slab")
    names_from = NameSource.ITEM

    def build(self) -> None:
        for order, name in enumerate(self.order.values):
            self.add(name, SlabItem(order=order, internal_name=name))
