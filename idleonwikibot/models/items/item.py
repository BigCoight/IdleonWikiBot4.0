"""One item, joined to everything the game says about it."""

from __future__ import annotations

from collections.abc import Iterable, Iterator
from enum import StrEnum

from pydantic import SerializeAsAny

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.bonus_face import BonusFace, counted
from idleonwikibot.models._core.term_row import TermRead
from idleonwikibot.models._core.types import Count, ShippedName
from idleonwikibot.models.items.base_item import BaseItem
from idleonwikibot.models.items.equipment_sets.item_set import ItemSet
from idleonwikibot.models.items.food_item import FoodItem
from idleonwikibot.models.items.golden_food_item import GoldenFoodItem
from idleonwikibot.models.items.item_source import ItemSource
from idleonwikibot.models.items.stamp_item import StampItem
from idleonwikibot.models.items.stat_item import StatItem
from idleonwikibot.models.world_1.anvil.recipe import Recipe


def of_kind[B: BaseItem](items: Iterable[tuple[str, Item]], kind: type[B]) -> Iterator[tuple[str, B]]:
    """Each item whose block is of ``kind``, with its block typed so."""
    for key, one in items:
        if isinstance(one.specific, kind):
            yield key, one.specific


class ItemReading(StrEnum):
    """How a stat formula's term reads an item, by its kind: a stamp, a stat item's misc stats, a golden
    food or a food."""

    STAMP = "stamp"
    MISC = "misc"
    GOLDEN_FOOD = "golden food"
    FOOD = "food"


class Item(Model):
    """The whole of an item: what it is, how it is made, where it comes from.

    An aggregator, built as a real repository rather than leaving the join to
    whoever reads the export, so what an item *is* is decided where it can fail
    loudly.

    **The parent carries the lot.** It held only the joins once, which made
    `SpecificItemRepo` a second page about the same 2,461 items and left a
    reader with two places to look up one thing.

    It is built **without `notes` and without the wiki `itemSet`**, because both
    come from repositories this project does not port. The absence is on the row
    -- there is no field for them -- rather than filled with an empty value.
    """

    internal_name: str
    display_name: ShippedName = None

    #: What the item **is** -- the price and type every item has, and the block
    #: that depends on its kind: an armour piece's stats, a card's card data, a
    #: stamp's bonus.
    #:
    #: ``SerializeAsAny`` because this is one of twenty models chosen by
    #: ``typeGen`` and the annotation can only name their root. Without it
    #: pydantic serialises by the *declared* type and every subclass field is
    #: dropped -- measured, a helmet keeps seven keys of twenty-one. The
    #: TypeScript is told the same thing: such a field is typed as the union the
    #: base already declares, so what the export says matches what it ships.
    specific: SerializeAsAny[BaseItem] | None = None

    #: How to craft it, where the anvil can.
    recipe: Recipe | None = None
    #: Everywhere it comes from.
    sources: list[ItemSource] = []
    #: The set its display name puts it in, whole, from `EquipmentSetMemberRepo` -- which
    #: is what a set *is*, since that repository is keyed by the item rather
    #: than by the set. The name alone stood here and lost the one thing the
    #: name does not say: how many items are in it, and so whether a patch put
    #: another one there.
    item_set: ItemSet | None = None
    #: Where the Picture Book lists it, numbered from 1 as the game numbers it.
    slab_order: Count | None = None

    class Meta:
        match_on = "internal_name"
        #: `slab_order` is where the Picture Book lists it -- a position in a
        #: menu, and the one field of this row that no patch note is about.
        #: Inserting a single item renumbers every item after it: 1,514 of
        #: 1.19 -> 1.20a's changed rows were that and nothing else.
        #: `SlabItemOrderRepo`, which is that number and two names, has no page
        #: for the same reason.
        #:
        #: `sources` is where the item comes from, which is a table about the
        #: *sources* rather than about the item: one item's line moves whenever
        #: any monster, shop or handler that gives it moves.
        hide = ("slab_order", "sources", "internal_name")
        #: The set is the item's, not a thing of its own: `EquipmentSetMemberRepo` is keyed
        #: by the item and every row of it says one item's set. So its two
        #: fields are written on the item rather than under a heading.
        lift = ("item_set", "specific")
        #: Its recipe and its kind's block carry its name again.
        follows = {"recipe": ("display_name",), "specific": ("display_name",)}

    def render(self) -> str:
        return str(self.display_name or self.internal_name)

    def bonus_face(self, slot: int | None, text: str) -> BonusFace:
        """An item by its name; a stamp's curve, a golden food's amount."""
        specific = self.specific
        curve = specific.stamp_data.bonus_curve if isinstance(specific, StampItem) else None
        amount = specific.golden_food_data.amount if isinstance(specific, GoldenFoodItem) else None
        return BonusFace(name=self.display_name, text=text, curve=counted(curve), amount=amount)

    def term_read(self, reading: str) -> TermRead | None:
        """The item by what its kind's block keys it by, and the words for that bonus: a stamp by its effect,
        a stat item by its misc stats, a golden food by its key, a food by its key; any other kind does not
        count."""
        held, named = self.specific, ItemReading(reading)
        if named is ItemReading.STAMP and isinstance(held, StampItem):
            return TermRead(keys=[(str(held.stamp_data.effect), None)], words=[str(held.bonus)])
        if named is ItemReading.MISC and isinstance(held, StatItem):
            return TermRead(keys=[(str(held.misc_1), None), (str(held.misc_2), None)], words=[""])
        if named is ItemReading.GOLDEN_FOOD and isinstance(held, GoldenFoodItem):
            return TermRead(keys=[(str(held.golden_food_data.key), None)], words=[str(held.golden_food_data.effect)])
        if named is ItemReading.FOOD and isinstance(held, FoodItem):
            return TermRead(keys=[(str(held.key), None)], words=[str(held.description)])
        return None
