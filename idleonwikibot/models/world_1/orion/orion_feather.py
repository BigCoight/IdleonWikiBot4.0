"""Feather."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.columns import column
from idleonwikibot.models._core.types import DisplayText, Numeric


class OrionFeather(Model):
    """One row of `Owlz`, the feather-generation upgrades.

    **Column 6 is not covered by the developer's notes.** Their comment names
    six things against a row seven wide, so the last one keeps a position.
    """

    name: DisplayText = column(0)
    #: The developer's notes: `COST`.
    cost: Numeric = column(1)
    #: The developer's notes: `COST EXPONENT`.
    cost_exponent: Numeric = column(2)
    #: The developer's notes: `FEATHER PRODUCTION REQ`. The word `Nah` on 8
    #: of the 29 rows, which is their own way of writing *no requirement*.
    feather_requirement: DisplayText = column(3)
    bonus1: DisplayText = column(4)
    bonus2: DisplayText = column(5)
    #: What each level adds: Poppy's panel writes `level * this` where the description
    #: has `{`. Orion's rows hold `0`.
    bonus_per_level: Numeric | None = column(6, default=None)

    class Meta:
        width = 7
        match_on = "name"

    def render(self) -> str:
        return str(self.name)
