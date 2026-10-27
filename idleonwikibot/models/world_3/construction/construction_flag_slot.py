"""One Construction board slot and the flag requirement a player reads."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, Numeric


class ConstructionFlagSlot(Model):
    """A slot of the main board or a tiny column, and what a flag there needs.

    ``requirement`` is ``WorkbenchStuff("FlagReq", slot)``, the figure the
    board shows; None for a slot a new account starts with open.
    """

    slot: Count
    #: ``main`` or ``tiny``.
    board: str
    #: From 0, top to bottom.
    row: Count
    #: From 0, left to right; a tiny slot's is its column, 0 left and 1 right.
    column: Count
    requirement: Numeric | None = None

    class Meta:
        match_on = "slot"
        hide = ("row", "slot")

    def render(self) -> str:
        return f"{self.board} {self.row},{self.column}: {self.requirement if self.requirement is not None else 'open'}"
