"""One ``FishPools`` entry: a pool's six lists, read side by side."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.columns import column
from idleonwikibot.models._core.types import Count, Numeric


class FishPoolLists(Model):
    """A pool's lists, the *n*th entry of each making one fish; the efficiency list may be one shorter."""

    fish: list[str] = column(0)
    exp_given: list[Count] = column(1)
    damage_dealt: list[Count] = column(2)
    efficiency_required: list[Count] = column(3)
    card_drop: list[str] = column(4)
    card_chance: list[Numeric] = column(5)
