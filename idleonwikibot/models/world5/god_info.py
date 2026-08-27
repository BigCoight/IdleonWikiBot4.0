"""One divinity god."""

from __future__ import annotations

from idleonwikibot.models.base import Model
from idleonwikibot.models.base import column as at
from idleonwikibot.models.types import Count, DisplayText, Numeric


class GodInfo(Model):
    """A god: its two bonuses, its blessing, and where it sits on the map.

    ``bonus_index`` points at another row of the same section, which is where
    the god's *major* and *passive* bonus text actually lives. 3.0 followed that
    pointer and copied the three values onto the row, so the section's own row
    for a god carried one god's name and another's bonuses. 4.0 keeps the
    pointer and reports one that leads nowhere, which is the difference between
    a link and a silent copy.
    """

    name: DisplayText = at(0)
    major_bonus: DisplayText = at(1)
    passive_bonus: DisplayText = at(2)
    passive_max: Count = at(3)
    blessing_base_cost: Count = at(4)
    blessing_increment: Numeric = at(5)
    blessing_bonus: DisplayText = at(6)
    pre_unlock_message: DisplayText = at(7)
    x: Count = at(8)
    y: Count = at(9)
    link_x: Count = at(10)
    link_y: Count = at(11)
    hue_adjust: Count = at(12)
    #: The row of `GodsInfo` whose bonus text this god actually shows.
    bonus_index: Count = at(13)
    blessing_per_level: Count = at(14)

    class Meta:
        width = 15
        match_on = "name"

    def render(self) -> str:
        return str(self.name)
