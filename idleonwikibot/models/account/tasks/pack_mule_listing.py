"""The Pack Mule Crafter lists: each list's crafts in order, the Smithing level each task level needs, and
the raw materials each list takes."""

from __future__ import annotations

import builtins

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, ItemId


class PackMuleHard(Model):
    """A hard item: one the tab lists are chosen without (``overrides/tables/pack_mule_hard_items``)."""

    item: ItemId
    #: Its name, for a reader of the file.
    name: str


class PackMulePart(Model):
    """An ingredient of a craft: the item, and how many of it."""

    item: ItemId
    quantity: Count


class PackMuleCraft(Model):
    """One craft of a list: its place in the list (from 1), the item, the Smithing level its recipe needs, its
    ingredients, and the task level the list reaches with it, where it reaches one."""

    list: str
    order: Count
    item: ItemId
    smithing: Count
    materials: builtins.list[PackMulePart]
    reaches: Count | None = None

    class Meta:
        hide = ("order",)


class PackMuleLevel(Model):
    """A task level: the items it counts, and the Smithing level each list needs to reach it (none for a list the
    build cannot make)."""

    level: Count
    items: Count
    fewest: Count | None = None
    lowest: Count | None = None
    tab2: Count | None = None
    tab3: Count | None = None
    tab4: Count | None = None


class PackMuleMaterial(Model):
    """A raw material a whole list takes, summed over its crafts."""

    list: str
    item: ItemId
    quantity: Count
