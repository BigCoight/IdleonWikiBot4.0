"""DreamUpgrade."""

from __future__ import annotations

from idleonwikibot.models.base import Model, column
from idleonwikibot.models.types import Count, DisplayText, MaybeNumeric


class EquinoxUpgrade(Model):
    """One DreamUpgrade row."""

    name: DisplayText = column(0)
    upgrade: DisplayText = column(1)
    #: `UpgMaxLV` is this plus the cloud and other bonuses to it.
    max_level: Count = column(2)
    #: What each level adds: written as `level * this` where the description has `}`.
    bonus_per_level: MaybeNumeric = column(3)

    class Meta:
        width = 4
        # Keyed by the upgrade's number, and the game gives it a name.
        title = "name"
