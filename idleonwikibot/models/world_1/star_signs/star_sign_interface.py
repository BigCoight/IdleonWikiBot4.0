"""Where the constellation interface draws a star sign: one ``SSignInfoUI`` row."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.columns import column
from idleonwikibot.models._core.types import Count


class StarSignInterface(Model):
    """One ``SSignInfoUI`` row, naming its sign by the sign's index in its first column."""

    sign: str = column(0)
    x: Count = column(1)
    y: Count = column(2)
    previous_required: Count = column(3)
    cost: Count = column(4)
