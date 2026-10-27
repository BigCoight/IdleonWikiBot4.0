"""The price of one more captain or ship slot."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count


class SailingSlotCost(Model):
    """The gold bars the next captain slot and the next ship slot cost."""

    #: The slot bought, counting the one every player starts with as 1.
    slot: Count
    #: The least whole number of gold bars the game's ``>=`` accepts.
    captain_cost: Count
    ship_cost: Count

    class Meta:
        match_on = "slot"
        hide = ("slot",)

    def render(self) -> str:
        return f"slot {self.slot}: {self.captain_cost} / {self.ship_cost}"
