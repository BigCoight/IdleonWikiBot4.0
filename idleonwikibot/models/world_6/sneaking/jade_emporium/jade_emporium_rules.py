"""The Jade Emporium's loose constants: the golden foods its bonus covers."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model


class JadeEmporiumRules(Model):
    """The Jade Emporium's loose constants: the golden foods its bonus covers.

    One row, from entries of the game's ragged lists that belong to no table of
    their own.
    """

    #: The golden foods `Ninja("EmporiumBonus", 1)` loops over: every third value of the entry. The two numbers before each are asked about.
    golden_foods: list[str]

    def render(self) -> str:
        return "JadeEmporiumRules"
