"""One place in the Jade Emporium's display order."""

from __future__ import annotations

from idleonwikibot.models.base import Model
from idleonwikibot.models.types import Count, DisplayText


class JadeEmporiumSlot(Model):
    """One Jade Emporium upgrade, at the place the Emporium shows it.

    The order is ``NinjaInfo[24]``, a list of ``JadeUpg`` row numbers. The
    Emporium lists its upgrades in that order, not in ``JadeUpg``'s own.
    """

    #: The place in the Emporium, from 0.
    position: Count
    #: The upgrade's row number in ``JadeUpg``.
    upgrade_index: Count
    #: The upgrade's name, or `None` where the row is a placeholder
    #: (``UNDER_CONSTRUCTION``) or ``JadeUpg`` has no such row.
    upgrade: DisplayText | None = None

    class Meta:
        match_on = "position"

    def render(self) -> str:
        return f"{self.position}: {self.upgrade or self.upgrade_index}"
