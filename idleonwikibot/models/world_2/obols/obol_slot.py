"""One obol slot and the level that opens it."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.columns import column as at
from idleonwikibot.models._core.types import Count


class ObolSlot(Model):
    """One slot of `ObolXYcoords[0]` (a character's) or `[1]` (the family's).

    Each slot is `[x, y, shape, level]`. The shape indexes `ObolShapes`
    (`Circle`, `Square`, ...), and the level is what the character or family
    must reach before the slot opens. `x` and `y` are where the slot is drawn;
    the wiki groups its cells by screen row and orders them by `x`, not by list
    position.

    Entries 2 and 3 of the same list are not slots the level check reads and
    are not modelled here.
    """

    #: `0` for a character's own obols, `1` for the family's.
    tab: Count
    #: Position within the tab's list.
    index: Count
    x: Count = at(0)
    y: Count = at(1)
    #: Index into `ObolShapes`.
    shape: Count = at(2)
    level_required: Count = at(3)

    class Meta:
        width = 4
        hide = ("index",)

    def render(self) -> str:
        return f"tab {self.tab} slot {self.index}: level {self.level_required}"
