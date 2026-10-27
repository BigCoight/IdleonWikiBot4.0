"""The event-shop stickers Farming's Sticker Depot shows."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, DisplayText


class FarmingEventSticker(Model):
    """An event-shop upgrade the Sticker Depot draws as a sticker once owned.

    **It counts toward no sticker total**: the depot shows it after the farmed
    stickers, and ``TotalStickers`` sums only those. ``event_shop`` is the
    upgrade's index in the event shop, ``sprite`` the picture the depot draws.
    """

    event_shop: Count
    name: DisplayText
    description: DisplayText
    sprite: str

    class Meta:
        match_on = "event_shop"

    def render(self) -> str:
        return str(self.name)
