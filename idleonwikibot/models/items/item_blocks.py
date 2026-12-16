"""An item's kind-specific blocks, each a row of its own table: a table without nesting holds no object on the
item. What repeats the item's own fields (a card's, toolkit's or trap box's name, a set's item) is left out,
and so is a constant (a stamp's material is always one item, its quantity the sentinel -1)."""

from __future__ import annotations

from pydantic import Field

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.flat_row import filled
from idleonwikibot.models._core.types import Count
from idleonwikibot.models.cards.card import Card
from idleonwikibot.models.cards.card_chance import CardChance
from idleonwikibot.models.items.card_item import CardItem
from idleonwikibot.models.items.equipment_sets.item_set import ItemSet
from idleonwikibot.models.items.golden_food_item import GoldenFoodData
from idleonwikibot.models.items.stamp_item import StampItem
from idleonwikibot.models.world_1.statues.statue import StatueData
from idleonwikibot.models.world_2.fishing.fishing_toolkit import FishingToolkit
from idleonwikibot.models.world_3.trapping.trap_box import TrapBoxTime


class ItemSetEntry(Model):
    """One set an item is in (two items are in more than one)."""

    item: str
    membership: ItemSet = Field(exclude=True)

    def derived(self) -> dict[str, object]:
        one = self.membership
        return filled({"set_name": one.set_name, "slot": one.slot, "members": one.members,
                       "tools_needed": one.tools_needed, "weapons_needed": one.weapons_needed,
                       "bonus": one.bonus, "effect": one.effect})


class CardEntry(Model):
    """A card's own row and its chance as a card list shows it (`CardChanceRepo`): its drop chance, else its
    other sources'."""

    item: str
    block: CardItem = Field(exclude=True)
    card: Card = Field(exclude=True)
    chance: CardChance | None = Field(default=None, exclude=True)

    def derived(self) -> dict[str, object]:
        one = self.card
        return filled({"card_id": one.id, "monster": one.monster, "tier_requirement": one.tier_requirement,
                       "effect": one.effect, "bonus": one.bonus, "category": one.category, "order": one.order,
                       "drop_chance": None if self.chance is None else self.chance.chance})


class StampEntry(Model):
    """A stamp's number in its book, its bonus's words and code, its curve, and its costs."""

    item: str
    block: StampItem = Field(exclude=True)

    def derived(self) -> dict[str, object]:
        stamp = self.block.stamp_data
        scaling = stamp.scaling
        return filled({
            "item_id": self.block.item_id, "effect_text": self.block.bonus, "effect_code": stamp.effect,
            "scaling_func": scaling.func if scaling else None, "scaling_x1": scaling.x1 if scaling else None,
            "scaling_x2": scaling.x2 if scaling else None, "material_item": stamp.material.item,
            "material_cost_base": stamp.material_cost_base, "material_cost_growth": stamp.material_cost_growth,
            "coin_cost_base": stamp.coin_cost_base, "coin_cost_growth": stamp.coin_cost_growth,
            "upgrade_interval": stamp.upgrade_interval, "material_text_offset": stamp.material_text_offset,
            "overlevel_skill": stamp.overlevel_skill, "upgrade_text": stamp.upgrade_text,
        })


class StatueEntry(Model):
    """A statue's name, bonus, bonus per level and its ``dk`` column."""

    item: str
    statue: StatueData = Field(exclude=True)

    def derived(self) -> dict[str, object]:
        one = self.statue
        return filled({"statue_name": one.name, "effect": one.effect, "bonus_per_level": one.bonus, "dk": one.dk})


class ToolkitEntry(Model):
    """A fishing toolkit's experience, power, speed and depths."""

    item: str
    toolkit: FishingToolkit = Field(exclude=True)

    def derived(self) -> dict[str, object]:
        one = self.toolkit
        return filled({"fishing_exp": one.fishing_exp, "fishing_power": one.fishing_power,
                       "fishing_speed": one.fishing_speed, "depth1": one.depth1, "depth2": one.depth2,
                       "depth3": one.depth3, "depth4": one.depth4})


class GoldenFoodEntry(Model):
    """A golden food's effect and amount."""

    item: str
    food: GoldenFoodData = Field(exclude=True)

    def derived(self) -> dict[str, object]:
        return filled({"effect": self.food.effect, "amount": self.food.amount})


class TrapBoxTier(Model):
    """One of a trap box's times, at its place in the box's list (from 1)."""

    item: str
    ordering: Count
    tier: TrapBoxTime = Field(exclude=True)

    def derived(self) -> dict[str, object]:
        one = self.tier
        return filled({"time": one.time, "qty_x": one.qty_x, "exp_x": one.exp_x, "shiny_x": one.shiny_x})
