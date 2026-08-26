"""ArcadeBonus."""

from __future__ import annotations

from idleonwikibot.models.base import Model, column
from idleonwikibot.models.types import DisplayText, Numeric


class ArcadeBonus(Model):
    """One ArcadeBonus row."""

    effect: DisplayText = column(0)
    x1: Numeric = column(1)
    x2: Numeric = column(2)
    func: DisplayText = column(3)
    type: DisplayText = column(4)
    lvl_up_text: DisplayText = column(5)

    class Meta:
        width = 7
