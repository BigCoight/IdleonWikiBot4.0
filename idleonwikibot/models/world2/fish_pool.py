"""One fish in a fishing pool."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, Numeric


class FishingPoolEntry(Model):
    """A fish, and what catching it gives.

    The section holds a pool as six parallel lists rather than as rows, so this
    model is assembled by the repository from the *n*th entry of each. The
    efficiency list is one shorter than the other five: the first fish in every
    pool needs none, so it reads 0.
    """

    fish: str
    pool: str
    #: Position within the pool. `FishEquinox` and `MotherlodeFISH` list the
    #: same fish in all four slots, differing only in what the slot requires,
    #: so the slot is the identity and the fish is not.
    slot: Count
    exp_given: Count
    damage_dealt: Count
    efficiency_required: Count
    card_drop: str
    card_chance: Numeric

    class Meta:
        match_on = "slot"
        hide = ("slot",)

    def render(self) -> str:
        return f"{self.pool} {self.slot}: {self.fish}"
