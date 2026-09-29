"""Construction buildings."""

from __future__ import annotations

from idleonwikibot.models.base import Model
from idleonwikibot.models.common.component import Component
from idleonwikibot.models.types import Count, DisplayText, Numeric


class ConstructionBuilding(Model):
    """One tower or building.

    Its description and bonus text arrive as a single column split on the marker
    ``@ Current Bonuses: @``, and its two level-up costs are spread across four
    columns: names at 4 and 5, quantities at 6 and 7.
    """

    name: DisplayText
    description: DisplayText
    bonus: DisplayText
    level_up_req: list[Component] = []
    max_level: Count
    cost_increment: Numeric
    bonus_increment: list[Numeric] = []
    misc: Count

    class Meta:
        match_on = "name"

    def render(self) -> str:
        return self.name
