"""One food tier of a companion banner."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, Numeric


class CompanionFood(Model):
    """A banner's food tier: its treat's price, and what reaches it.

    The banner is ``legacy`` where ``OptionsListAccount[351]`` is 1 and
    ``other`` otherwise; the game names neither the banners' tiers nor their
    treats (``CompFood<tier>.png``).
    """

    banner: str
    tier: Count
    #: Pet crystals per treat, ``RunCodeOfType("COMP_foodCost")``.
    cost: Numeric
    #: Legacy's multiplier on its pull weights at this tier; `None` for the
    #: other banner.
    multiplier: Numeric | None = None
    #: The other banner's ``COMP_foodtypeOdds`` at this tier, as the game
    #: lists them; what each position weighs is not established.
    band_odds: list[Numeric] = []
    #: Legacy: the least boxes opened that reach the tier.
    boxes_to_reach: Count | None = None
    #: The goal the screen's bar counts to at this tier (``_GenINFO[159]``):
    #: for the other banner, the treats that guarantee its pull.
    goal: Count

    def render(self) -> str:
        return f"{self.banner} {self.tier}: {self.cost:g}"
