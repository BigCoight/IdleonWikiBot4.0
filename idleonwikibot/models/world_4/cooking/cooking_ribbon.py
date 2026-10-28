"""Cooking's ribbon ranks."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, Numeric


class CookingRibbon(Model):
    """One ribbon rank and the multiplier it gives a meal's bonus.

    ``base`` is ``RibbonBonus`` with none of its three extra terms; the others
    add the Emperor set's term, the Equinox dream's, both, and those two with
    the Jelly Operator bonus too (see :mod:`facts.world_4.cooking.ribbon_rules`). Each
    extra term is 0 until the rank reaches its step. ``rank_ones`` is the rank-1
    ribbons one of this rank merges from: two of a rank make one of the next.
    """

    rank: Count
    base: Numeric
    with_emperor: Numeric
    with_equinox: Numeric
    with_both: Numeric
    with_all: Numeric
    rank_ones: Count

    class Meta:
        match_on = "rank"

    def render(self) -> str:
        return f"Rank {self.rank}: {self.base:g}x"
