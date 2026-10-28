"""The Wind Walker's code-held rules."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Numeric


class WeaknessStep(Model):
    """An abomination on a map below ``below`` is weak to element ``element``."""

    below: float
    element: int


class WindwalkerRules(Model):
    """Constants of the game's code (``facts.world_6.compass.windwalker_rules``).

    Abomination ``i`` has ``hp(i)`` HP and is weak to ``weakness(map, column)``;
    Compass upgrade level ``LV`` costs ``cost(...)``. See the fact's module for
    each rule as the game writes it.
    """

    hp_base: Numeric
    hp_constant: Numeric
    hp_power_scale: Numeric
    hp_power: Numeric
    hp_square_scale: Numeric
    hp_growth: Numeric
    weakness_below: list[WeaknessStep]
    weakness_column: int
    elements: list[str]
    surplus_column: int
    surplus_word: str
    surplus_times: Numeric
    surplus_add: Numeric
    surplus_growth: Numeric
    dust_floor: Numeric
    cost_divisor: Numeric
    group_base: Numeric
    group_list: int
    group_scale: Numeric

    def hp(self, index: int) -> float:
        """Abomination ``index``'s HP."""
        grown = self.hp_constant + self.hp_power_scale * index**self.hp_power + self.hp_square_scale * index**2
        return float(self.hp_base + grown * self.hp_growth**index)

    def weakness(self, map_id: int, column: int) -> str:
        """The element an abomination on ``map_id`` is weak to; ``column`` is its row's ``weakness_column``."""
        for step in self.weakness_below:
            if map_id < step.below:
                return self.elements[step.element]
        return self.elements[column % len(self.elements)]

    def cost(self, base: float, growth: float, group_size: int, position: int, level: int, surplus: bool) -> float:
        """What raising a Compass upgrade from ``level`` costs, at the least dust price."""
        spread = max(1.0, (self.group_base - group_size / self.group_scale) ** position)
        cost = self.dust_floor * base / self.cost_divisor * spread * growth**level
        if surplus:
            cost += ((self.surplus_times * level) ** 2 + self.surplus_add * level) * self.surplus_growth**level
        return float(cost)

    def render(self) -> str:
        return f"abomination HP from {self.hp_base}; dust from {self.dust_floor}"
