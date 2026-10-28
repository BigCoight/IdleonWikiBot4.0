"""What Bubba's upgrade texts are filled with, from the game's code."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Numeric


class BubbaFills(Model):
    """Constants of ``_customBlock_Bubbastuff`` and Bubba's screen (``facts.world_3.bubba.bubba_fills``).

    Happi Boi's pats are ``log2(level) + min(level, pats_cap)`` rounded up;
    Buyer Grin's Happiness per upgrade is ``min(1, B) + happiness_most * B /
    (B + happiness_half)``; the upgrades at ``discounts`` show ``$`` as a
    discount.
    """

    pats_cap: Numeric
    happiness_most: Numeric
    happiness_half: Numeric
    discounts: list[int]
    #: `Bubbastuff("SmokeMeat_Multi")` multiplies Smoke Meat by these
    #: (`Spelunky[34]`).
    smoke_meat_multipliers: list[float] = []

    def render(self) -> str:
        return f"Bubba fills, discounts at {self.discounts}"
