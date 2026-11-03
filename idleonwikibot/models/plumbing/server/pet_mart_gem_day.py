"""PetMartGemDay."""

from __future__ import annotations

from enum import StrEnum

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count


class MultiplierFrom(StrEnum):
    """Where a day's multiplier came from."""

    #: The day's recorded line.
    RECORDED = "recorded"
    #: A hand-kept period (``overrides/tables/pet_mart_gem_multipliers``).
    OVERRIDE = "override"
    #: The server's multiplier now: neither recorded nor listed.
    CURRENT = "current"


class PetMartGemDay(Model):
    """The Pet Mart's free gems on one shop day: the game's rule at that day and multiplier."""

    shop_day: int
    #: The UTC date the day mostly falls on (its midpoint), ``YYYY-MM-DD``.
    date: str
    gems: Count
    multiplier: float
    multiplier_from: MultiplierFrom
