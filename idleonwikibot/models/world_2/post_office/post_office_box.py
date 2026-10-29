"""One post office box, and the three upgrades interleaved across its row."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.columns import column
from idleonwikibot.models._core.types import DisplayText, Numeric
from idleonwikibot.models.world_2.post_office.post_office_upgrade import PostOfficeUpgrade


class PostOfficeBox(Model):
    """One post office box and its three upgrades.

    The row interleaves them: upgrade *i* takes its numbers from columns
    ``i * 4 + 1`` through ``i * 4 + 4``, its key from ``16 + i``, and its
    investment requirement from ``12 + i`` -- except the first, which is free.
    """

    name: DisplayText = column(0)
    bonuses: list[PostOfficeUpgrade] = []
    max_level: Numeric = column(15)

    class Meta:
        match_on = "name"

    def render(self) -> str:
        return self.name
