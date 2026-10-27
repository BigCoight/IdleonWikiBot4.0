"""One slot of the Construction board's flag requirements."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, Numeric


class ConstructionFlagRequirement(Model):
    """A board slot and the number the game multiplies into its flag cost.

    `FlagReqs` holds one value per slot of the 8 by 12 board, row-major: slot
    `s` is row `s // 12`, column `s % 12`. The game shows **25 times** this value
    (`_customBlock_WorkbenchStuff("FlagReq", s)`), so the stored number is not
    the requirement a player reads and is not to be published as though it
    were.

    The sixteen slots holding `1` are the centre of the board, which the wiki
    marks `X`. The game has no branch treating `1` differently; the value is
    published as it stands.

    The Tiny Cogs requirements (slots 96 and later) are a formula in the same
    function and have no entry here.
    """

    #: The board position, row-major, twelve to a row.
    slot: Count
    #: The stored value; the displayed requirement is 25 times this.
    requirement: Numeric

    class Meta:
        match_on = "slot"
        hide = ("slot",)

    def render(self) -> str:
        return f"slot {self.slot}: {self.requirement}"
