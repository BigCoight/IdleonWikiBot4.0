"""What a vial costs to raise by one level."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count


class AlchemyVialLevel(Model):
    """One entry of `AlchemyVialQTYreq`, shared by every vial.

    The game reads `AlchemyVialQTYreq[level]` with the vial's **current**
    level, so `material_required` is the cost of the upgrade *from* `level`,
    and the upgrade reaches `level + 1` -- the wiki's "Vial Level". The liquid
    cost is a formula of the level and is not here.
    """

    #: The vial's current level, which indexes the list.
    level: Count
    #: How many of the vial's own item the upgrade takes.
    material_required: Count

    class Meta:
        match_on = "level"

    def render(self) -> str:
        return f"level {self.level}: {self.material_required}"
