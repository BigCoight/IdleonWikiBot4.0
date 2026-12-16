"""An item's kind-specific blocks, a repository for each kind's table, every one in `ItemRepo`'s item order."""

from __future__ import annotations

from idleonwikibot.models.items.card_item import CardItem
from idleonwikibot.models.items.fishing_toolkit_item import FishingToolkitItem
from idleonwikibot.models.items.golden_food_item import GoldenFoodItem
from idleonwikibot.models.items.item import of_kind
from idleonwikibot.models.items.item_blocks import (
    CardEntry,
    GoldenFoodEntry,
    ItemSetEntry,
    StampEntry,
    StatueEntry,
    ToolkitEntry,
    TrapBoxTier,
)
from idleonwikibot.models.items.stamp_item import StampItem
from idleonwikibot.models.items.statue_item import StatueItem
from idleonwikibot.models.items.trap_box_item import TrapBoxItem
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.cards.card_chance_repo import CardChanceRepo
from idleonwikibot.repos.items.equipment_sets.equipment_set_member_repo import (
    EquipmentSetMemberRepo,
)
from idleonwikibot.repos.items.item_repo import ItemRepo


class ItemSetEntryRepo(Repository[ItemSetEntry]):
    """Every set membership, keyed ``<item>:<set key>``: each item's sets in the section's order."""

    place = Place("Items", plumbing=True)

    every: ItemRepo
    #: None for a build older than equipment sets.
    sets: EquipmentSetMemberRepo | None

    def build(self) -> None:
        for item, _ in self.every.items():
            for one in self.sets.for_item(item) if self.sets else []:
                self.add(f"{item}:{one.key}", ItemSetEntry(item=item, membership=one))


class CardEntryRepo(Repository[CardEntry]):
    """Every card item holding its card's row and its chance."""

    place = Place("Items", plumbing=True)

    every: ItemRepo
    chances: CardChanceRepo

    def build(self) -> None:
        for item, block in of_kind(self.every.items(), CardItem):
            if block.card_data is not None:
                self.add(item, CardEntry(item=item, block=block, card=block.card_data, chance=self.chances.get(item)))


class StampEntryRepo(Repository[StampEntry]):
    """Every stamp."""

    place = Place("Items", plumbing=True)

    every: ItemRepo

    def build(self) -> None:
        for item, block in of_kind(self.every.items(), StampItem):
            self.add(item, StampEntry(item=item, block=block))


class StatueEntryRepo(Repository[StatueEntry]):
    """Every statue."""

    place = Place("Items", plumbing=True)

    every: ItemRepo

    def build(self) -> None:
        for item, block in of_kind(self.every.items(), StatueItem):
            self.add(item, StatueEntry(item=item, statue=block.statue_data))


class ToolkitEntryRepo(Repository[ToolkitEntry]):
    """Every fishing toolkit."""

    place = Place("Items", plumbing=True)

    every: ItemRepo

    def build(self) -> None:
        for item, block in of_kind(self.every.items(), FishingToolkitItem):
            self.add(item, ToolkitEntry(item=item, toolkit=block.fishing_toolkit))


class GoldenFoodEntryRepo(Repository[GoldenFoodEntry]):
    """Every golden food."""

    place = Place("Items", plumbing=True)

    every: ItemRepo

    def build(self) -> None:
        for item, block in of_kind(self.every.items(), GoldenFoodItem):
            self.add(item, GoldenFoodEntry(item=item, food=block.golden_food_data))


class TrapBoxTierRepo(Repository[TrapBoxTier]):
    """Every trap box's times, keyed ``<item>:<n>``, each box's in its order from 1."""

    place = Place("Items", plumbing=True)

    every: ItemRepo

    def build(self) -> None:
        for item, block in of_kind(self.every.items(), TrapBoxItem):
            for at, tier in enumerate(block.trap_box.times, start=1):
                self.add(f"{item}:{at}", TrapBoxTier(item=item, ordering=at, tier=tier))
