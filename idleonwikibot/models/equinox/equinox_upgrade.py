"""DreamUpgrade."""

from __future__ import annotations

from idleonwikibot.models.base import Model, column
from idleonwikibot.models.types import Count, DisplayText, MaybeNumeric


class EquinoxUpgrade(Model):
    """One DreamUpgrade row."""

    name: DisplayText = column(0)
    upgrade: DisplayText = column(1)
    x1: Count = column(2)
    x2: MaybeNumeric = column(3)

    class Meta:
        width = 4
        # Keyed by the upgrade's number, and the game gives it a name.
        title = "name"
