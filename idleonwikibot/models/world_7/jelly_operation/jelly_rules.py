"""The Jelly Operator's code-held rules."""

from __future__ import annotations

import math
from fractions import Fraction

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Numeric


class JellyRules(Model):
    """Constants of ``_customBlock_JellyOperation`` (``facts.world_7.jelly_operation.jelly_rules``).

    - ``research_*``: the Research level the upgrade at a place in the buying
      order needs (``research_level``).
    - ``cost_*``: what a level of that upgrade costs in Bloodcells, before the
      discount upgrade ``discount_upgrade`` (Lower Cholesterol) divides every
      price by ``1 + its total / 100`` (``cost``).
    - ``exp_*``: the EXP a cell needs to leave a level (``exp_to_level``).
      Each level adds ``1 + total of upgrade level_damage_upgrade`` (Cell
      Mutilation) percent to that cell's damage, over ``level_damage_divisor``.
    - ``hp_*``, ``time_*``, ``attack_*``: the obstruction at a place in the
      fight order -- its HP, the seconds the operation lasts, and the frames
      between its kills once Critical Condition begins (``obstruction_hp``,
      ``obstruction_time``, ``obstruction_attack``).
    - ``cooldowns`` and ``damages``: each cell's base attack interval and
      damage, by cell, before ``cooldown_scale`` and ``damage_scale``. The
      interval is in frames, 60 a second.
    - ``cells_most``: the most cells the player can own, whatever the
      Cultivation upgrades add up to. ``cultivation_upgrades`` are those
      upgrades' ``JellyUPG`` rows: each one bought offers the next cell.
    - ``fever_upgrade``: the Feverizer's row; its level is how many fevers the
      player may pick among.
    - ``organelle_speed``: the speed the Organelle multiplies its neighbours'
      by, before a Sushi bonus the save adds.
    - ``viruses_base``: the Virus cells allowed with no Viral Injection
      (upgrade ``viruses_upgrade``), each of its levels allowing one more.
    - ``steroid_base``: the percent faster the Steroid button makes cells
      with no Stronkroid level (upgrade ``steroid_upgrade``), each of its
      levels adding one.
    """

    research_base: Numeric
    research_step: Numeric
    research_every: Numeric
    research_less_every: Numeric
    cost_floor: Numeric
    cost_position_divisor: Numeric
    cost_constant: Numeric
    cost_linear: Numeric
    cost_growth_base: Numeric
    cost_growth_after: Numeric
    cost_growth_divisor: Numeric
    cost_growth_from: Numeric
    cost_late_growth: Numeric
    cost_late_from: Numeric
    discount_upgrade: int
    exp_base: Numeric
    exp_growth: Numeric
    hp_listed: list[float]
    hp_base: Numeric
    hp_growth: Numeric
    hp_after: Numeric
    hp_tier_step: Numeric
    hp_tier_after: Numeric
    hp_tier_every: Numeric
    time_base: Numeric
    time_step: Numeric
    time_every: Numeric
    attack_least: Numeric
    attack_base: Numeric
    attack_step: Numeric
    attack_every: Numeric
    #: Whether the interval falls in steps (``floor(position / attack_every)``, up to 1.23)
    #: rather than smoothly (``position / attack_every``, 1.24 on).
    attack_stepped: bool = True
    cooldown_scale: Numeric
    cooldowns: list[float]
    damage_scale: Numeric
    damages: list[float]
    level_damage_upgrade: int
    level_damage_divisor: Numeric
    cells_most: int
    cultivation_upgrades: list[int]
    fever_upgrade: int
    organelle_speed: Numeric
    viruses_base: Numeric
    viruses_upgrade: int
    steroid_base: Numeric
    steroid_upgrade: int

    def research_level(self, position: int) -> int:
        """The Research level the upgrade at ``position`` in the buying order needs."""
        return int(
            self.research_base
            + self.research_step * position
            + position // self.research_every
            - position // self.research_less_every
        )

    def cost_scale(self, position: int) -> Fraction:
        """The price of level 0 of the upgrade at ``position``, for a base of 1.

        0 at position 0, which the game gives away. Multiplied by
        ``max(cost_floor, base or 1) * growth ** level`` for a level's price.
        Exact, so a price past 1e20 is written to the unit.
        """
        if position == 0:
            return Fraction(0)

        def exact(value: float) -> Fraction:
            return Fraction(str(value))

        grow = exact(self.cost_growth_base) + Fraction(
            max(0, position - int(self.cost_growth_after)), int(self.cost_growth_divisor)
        )
        return (
            (1 + Fraction(position, int(self.cost_position_divisor)))
            * (exact(self.cost_constant) + exact(self.cost_linear) * position + position**2)
            * grow ** max(0, position - int(self.cost_growth_from))
            * exact(self.cost_late_growth) ** max(0, position - int(self.cost_late_from))
        )

    def price(self, position: int, base: float, growth: float, level: int) -> Fraction:
        """What raising the upgrade at ``position`` from ``level`` costs.

        ``base`` and ``growth`` are its ``JellyUPG`` columns 4 and 2; a base of 0
        is read as 1, and none is below ``cost_floor``.
        """
        scale = max(Fraction(str(self.cost_floor)), Fraction(str(base)) if base else Fraction(1))
        return scale * self.cost_scale(position) * Fraction(str(growth)) ** level

    def obstruction_hp(self, position: int) -> float:
        """The HP of the obstruction at ``position`` in the fight order."""
        if position < len(self.hp_listed):
            return self.hp_listed[position]
        tier = math.floor((position - self.hp_tier_after) / self.hp_tier_every)
        return float(
            self.hp_base * self.hp_growth ** (position - self.hp_after) * (1 + self.hp_tier_step * tier)
        )

    def obstruction_time(self, position: int) -> float:
        """The seconds an operation on the obstruction at ``position`` lasts."""
        return float(self.time_base + self.time_step * (position // self.time_every))

    def obstruction_attack(self, position: int) -> float:
        """The frames between the obstruction's kills in Critical Condition."""
        steps = position // self.attack_every if self.attack_stepped else position / self.attack_every
        return float(max(self.attack_least, self.attack_base - self.attack_step * steps))

    def exp_to_level(self, level: int) -> float:
        """The EXP a cell at ``level`` needs to reach the next one."""
        return float(self.exp_base * self.exp_growth**level)

    def render(self) -> str:
        return f"Jelly Operator upgrades from Research level {self.research_base}"

    class Meta:
        show = ("cost_position_divisor",)
