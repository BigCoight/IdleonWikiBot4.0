"""Pet arena enemies."""

from __future__ import annotations

from idleonwikibot.models.base import Model, column
from idleonwikibot.models.types import DisplayText, Numeric


class TerritoryEnemy(Model):
    """One enemy in a pet arena battle.

    Four consecutive columns: which enemy, its health, colour and size.
    """

    id: DisplayText = column(0)
    health: Numeric = column(1)
    colour: Numeric = column(2)
    size: Numeric = column(3)

    class Meta:
        width = 4
        leaf = True
        match_on = "id"

    def render(self) -> str:
        return f"{self.id} ({self.health:g} hp)"
