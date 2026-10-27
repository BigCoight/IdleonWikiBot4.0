"""One Ninja Twin slot."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, Numeric


class SneakingTwin(Model):
    """Where a character's Ninja Twin starts, and what untying it takes.

    From three `NinjaInfo` entries by position. A new account's twin *n*
    starts on floor `NinjaInfo[7][n]` and is untied once its untie count
    reaches `NinjaInfo[8][n]`.
    """

    #: The character slot, from 0.
    slot: Count
    #: `NinjaInfo[7]`: the floor the twin starts on, from 0.
    start_floor: Count
    #: `NinjaInfo[8]`: the untie count at which the twin is untied. 0 on the
    #: first slot, which starts untied.
    untie_required: Numeric
    #: `NinjaInfo[6]`: the x offset of the untie bar's picture, copied to the
    #: sneaking screen's `_GenINFO[89]`.
    untie_bar_x_offset: Numeric

    class Meta:
        match_on = "slot"
        hide = ("slot",)

    def render(self) -> str:
        return f"Slot {self.slot + 1}"
