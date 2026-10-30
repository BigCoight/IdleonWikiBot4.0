"""What the Royal Armory's upgrade texts are filled with, from the game's code."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Numeric


class ArmoryUnits(Model):
    """Kingdom Sovereignty's recruits: the unit each level brings, and where.

    Level ``n`` (from 0, the level before the purchase) recruits a
    ``kinds[kind_by_level[n]]`` for World ``world_by_level[n]``; at
    ``all_recruited`` the screen says every unit is recruited.
    """

    kinds: list[str]
    kind_by_level: list[int]
    world_by_level: list[int]
    all_recruited: int


class ArmoryOutposting(Model):
    """Compounding Outposting's choices, one active at a time.

    Choice ``i`` multiplies ``names[i]`` by ``1 + most[i] * N / (half + N)``,
    where ``N`` is the outposts built less ``outposts_offset``, at least 1.
    """

    names: list[str]
    most: list[float]
    outposts_offset: int
    half: int


class ArmoryRankLine(Model):
    """Trading Rank's added line: ``text`` with ``X`` the rank step, which is
    ``step_from`` less the upgrade's bonus, drawn once the bonus is at least 1."""

    text: str
    step_from: int


class ArmoryRankExpRows(Model):
    """Row ``first + i`` fills `$` with ``BarExpRate_Base(rate[i])``."""

    first: int
    rate: list[int]


class ArmoryFills(Model):
    """The Armory screen's `$` branches and the constants under them (``facts.world_6.royal_armory.armory_fills``).

    ``rows`` and ``ranges`` are the upgrade rows the screen fills `$` for, a
    range inclusive. ``rank_exp_rows`` maps a row ``first + i`` of the range
    starting there to ``BarExpRate_Base(rate[i])``, which reads
    ``UnitSpecEffect(rate_units[...])``; ``unit_rows`` names the upgrade whose
    bonus each unit is. The rest are each formula's constant:

    - ``worker_base + bonus``: a Worker's Collection Rate bonus (%).
    - ``guard_base + bonus``: a Guard's connection range (px).
    - ``militia_base * (1 + bonus/100)``: monsters a Militia clears per hour.
    - ``support_base * (1 + bonus/100)``: a Support Camp's EXP and
      Collection Rate boost (%), the multiplier being one plus it in hundredths.
    - ``savage_base * (1 + bonus/100)``: a Savage Stronghold's multiplier.

    In each of those three, ``bonus`` is the upgrade at ``<name>_row``.
    - ``1 + (purify_base + bonus)/100``: a Purified Map's Collection Rate multiplier.
    - ``grade_bonus``: the Collection Rate per Resource Grade (%).
    - ``parchment_chance``: the Parchment drop chance once the upgrade at
      ``parchment_row`` is bought, times ``1 + bonus/100`` of the one at
      ``surplus_row``.
    - ``1 / marble_base``: the Marble drop chance on the screen, before bonuses;
      a world's marble is ``1 / (marble_base + marble_growth * w^2)``, ``w`` the
      world counted from 0.
    - ``recycle_cap``: Parchment Recycling's most, as a fraction.
    - A Peacetime Militia gives ``BarExpRate_Base(peacetime_rate)`` over
      ``peacetime_divisor``.
    """

    rows: list[int]
    ranges: list[list[int]]
    units: ArmoryUnits
    outposting: ArmoryOutposting
    rank_line: ArmoryRankLine
    rank_exp_rows: ArmoryRankExpRows
    rate_units: list[int]
    unit_rows: dict[str, int]
    peacetime_rate: int
    peacetime_divisor: Numeric
    worker_base: Numeric
    guard_base: Numeric
    militia_base: Numeric
    militia_row: int
    support_base: Numeric
    support_row: int
    savage_base: Numeric
    savage_row: int
    purify_base: Numeric
    grade_bonus: Numeric
    parchment_row: int
    parchment_chance: Numeric
    surplus_row: int
    recycle_cap: Numeric
    marble_base: Numeric
    marble_growth: Numeric

    def render(self) -> str:
        return f"Armory fills for {len(self.rows)} rows and {len(self.ranges)} ranges"

    class Meta:
        hide: tuple[str, ...] = ("militia_row", "parchment_row", "savage_row", "support_row", "surplus_row")


class MarbleDrops(Model):
    """How a monster's kill rolls a Royal Marble (``facts.world_6.royal_armory.armory_fills``).

    The roll is the marble chance of the world the map is in, ``floor(map /
    map_span)``, times ``max(1, early - marbles found)``: the first marbles are
    likelier. The marble is the item ``item_stem`` and the world, from 0.
    """

    map_span: int
    early: Numeric
    item_stem: str
    #: A factor on the whole roll: 0.25 from 1.20c to 1.21, none (1) before and after.
    scale: Numeric = 1

    def render(self) -> str:
        return f"{self.item_stem}<world>, worlds of {self.map_span} maps, early boost {self.early}"
