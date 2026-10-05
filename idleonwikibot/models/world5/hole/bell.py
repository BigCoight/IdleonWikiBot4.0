"""The Hole's bell."""

from __future__ import annotations

from idleonwikibot.models.base import Model
from idleonwikibot.models.common.level_curve import BonusCurved, LevelCurve
from idleonwikibot.models.types import Count, DisplayText, Numeric


class BellAction(Model):
    """One thing the bell can be told to do.

    Nothing about these is in the bundle -- it drives the four actions by index
    and never names them -- so both fields come from
    `overrides/tables/hole_tables.toml`.
    """

    index: Count
    name: str
    description: str

    class Meta:
        match_on = "name"

    def render(self) -> str:
        return str(self.name)


class BellBonus(BonusCurved):
    """One bonus the bell can roll, and how much of it a level gives.

    `HolesInfo[59]` is a flat list read two at a time: a description then its
    per-level value. The pairing is the game's, not an assumption -- an odd
    trailing entry is reported rather than paired with nothing.
    """

    index: Count
    description: DisplayText
    value: Numeric

    class Meta:
        match_on = "index"

    def render(self) -> str:
        return f"{self.description} ({self.value})"

    def own_curve(self) -> LevelCurve | None:
        """``level × HolesInfo[59][2t+1]`` (``Holes("BellBonuss")``)."""
        return LevelCurve.per_level(self.value)
