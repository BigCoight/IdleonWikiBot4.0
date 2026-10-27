"""One place in the event shop's lineup."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, DisplayText


class EventShopLineupSlot(Model):
    """One upgrade the event shop has on sale, in the order it shows them.

    The lineup is the event screen's own ``_GenINFO[38]``, a list of
    ``NinjaInfo[39]`` upgrade numbers the build puts on sale; the shop shows
    them four to a page.
    """

    #: The place in the lineup, from 0.
    position: Count
    #: The upgrade's number in `NinjaInfo[39]` (`EventShopUpgradeRepo`'s ``index``).
    upgrade_index: Count
    #: The upgrade's name, or `None` where `NinjaInfo[39]` has no such upgrade.
    upgrade: DisplayText | None = None

    class Meta:
        match_on = "position"
        hide = ("position", "upgrade_index")

    def render(self) -> str:
        return f"{self.position}: {self.upgrade or self.upgrade_index}"
