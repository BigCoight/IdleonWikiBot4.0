"""CoralReefUpgrade."""

from __future__ import annotations

from idleonwikibot.models.base import Model, column
from idleonwikibot.models.types import DisplayText, Numeric


class CoralReefUpgrade(Model):
    """One row of the game's CoralReef data."""

    desc: DisplayText = column(0)
    x0: Numeric = column(1)
    x1: Numeric = column(2)
    x2: Numeric = column(3)
    x3: Numeric = column(4)
    x4: Numeric = column(5)
    x5: Numeric = column(6)
    x6: Numeric = column(7)
    x7: Numeric = column(8)
    x8: Numeric = column(9)
    x9: Numeric = column(10)
    x10: Numeric = column(11)
    x11: Numeric = column(12)

    class Meta:
        width = 14
