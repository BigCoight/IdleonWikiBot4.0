"""Lab chips."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.common.component import Component
from idleonwikibot.models._core.types import DisplayText, Flag, Numeric


class LabChip(Model):
    """One lab chip.

    Its three crafting requirements are three (item, quantity) pairs laid out
    consecutively from column 3.
    """

    name: DisplayText
    bonus: DisplayText
    description: DisplayText
    requirements: list[Component] = []
    bool1: Flag
    stat: DisplayText
    base_value: Numeric

    class Meta:
        match_on = "name"

    def render(self) -> str:
        return self.name
