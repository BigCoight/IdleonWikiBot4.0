"""The Refinery's loose constants: power caps."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model


class RefineryRules(Model):
    """The Refinery's loose constants: power caps.

    One row, from entries of the game's ragged lists that belong to no table of
    their own.
    """

    #: `Refinery("PowerCAP", rank)`: the power a salt's rank caps at, and never below 25. The last entry is the one every higher rank reads.
    power_caps: list[float]

    def render(self) -> str:
        return "RefineryRules"
