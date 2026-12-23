"""What the Celestial Skulls give, in the wiki's words."""

from __future__ import annotations

from collections.abc import Sequence

from idleonwikibot.core.wiki.calculator import RuleOutput
from idleonwikibot.core.wiki.numbers import figure
from idleonwikibot.models.world_4.rift.celestial_skull import CelestialSkullBonus

#: Each bonus's name: the multipliers by their numbers in the game's rule.
BONUSES = {"0": "Class EXP multiplier", "1": "Drop Rarity multiplier", "2": "Research EXP multiplier",
           "multikill": "Max Multikill tier"}


def skull_bonus_name(one: CelestialSkullBonus) -> str:
    return BONUSES[one.bonus]


def each_skull_adds(one: CelestialSkullBonus) -> str:
    """``+5%`` for a multiplier, ``+1`` for the tiers."""
    return f"+{figure(one.per_skull)}{'%' if one.percent else ''}"


def named_apart(one: CelestialSkullBonus) -> str | None:
    """Said of the tiers, which the game names apart from the multipliers it lists as the skulls' bonuses."""
    return None if one.percent else "Named separately by the game"


def skull_bonus_outputs(rows: Sequence[CelestialSkullBonus]) -> list[RuleOutput]:
    """The calculator's line for each bonus: its value at the skulls claimed."""
    return [RuleOutput(id=f"skullBonus{at}", label=skull_bonus_name(one), formula=one.formula)
            for at, one in enumerate(rows)]
