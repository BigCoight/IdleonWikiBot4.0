"""DreamUpgrade."""

from __future__ import annotations

from idleonwikibot.models.base import Model, column
from idleonwikibot.models.types import Count, DisplayText, MaybeNumeric


class DreamUpgrade(Model):
    """One Equinox dream upgrade.

    The Equinox screen's ``UpgMaxLV`` starts from column 2 and adds what dream
    clouds give, and it writes the upgrade's text with ``}`` as the upgrade's
    level times column 3.
    """

    name: DisplayText = column(0)
    upgrade: DisplayText = column(1)
    #: The highest level before dream clouds raise it.
    base_max_level: Count = column(2)
    #: What each level adds (the text's ``}`` is the level times this).
    bonus_per_level: MaybeNumeric = column(3)

    class Meta:
        width = 4
        # Keyed by the upgrade's number, and the game gives it a name.
        title = "name"
