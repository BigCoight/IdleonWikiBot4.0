"""GamingBox."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.columns import column
from idleonwikibot.models._core.types import Count, DisplayText


class GamingBox(Model):
    """One GamingBox row."""

    name: DisplayText = column(0)
    cost_a: Count = column(1)
    cost_b: Count = column(2)
    draw_x: Count = column(3)
    draw_y: Count = column(4)
    click_width: Count = column(5)
    click_height: Count = column(6)
    clipboard_width: Count = column(7)
    clipboard_height: Count = column(8)
    desc: DisplayText = column(9)
    item_x: Count = column(10)
    item_y: Count = column(11)
    background_x: Count = column(12)
    background_y: Count = column(13)

    class Meta:
        width = 14
        match_on = "name"

    def render(self) -> str:
        return str(self.name)
