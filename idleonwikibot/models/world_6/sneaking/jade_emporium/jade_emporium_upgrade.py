"""Jade Emporium upgrades."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.columns import column
from idleonwikibot.models._core.types import Count, DisplayText


class JadeEmporiumUpgrade(Model):
    """One Jade Emporium upgrade.

    Source row, seven columns wide::

        Quick_Ref_Access 500 1 0 filler filler Adds_the_Sneaking_skill_to_your_...

    Columns 4 and 5 are filler in every row, so they are simply not declared --
    carrying them as ``filler1`` and ``filler2`` puts them in the exported
    JSON.
    """

    name: DisplayText = column(0)
    cost: Count = column(1)
    cost_multiplier: Count = column(2)
    image_id: Count = column(3)
    bonus: DisplayText = column(6)

    class Meta:
        width = 7
        match_on = "name"
        hide: tuple[str, ...] = ("image_id",)
