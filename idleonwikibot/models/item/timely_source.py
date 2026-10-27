"""A time-limited way to get an item."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.source_kind import SourceKind
from idleonwikibot.models._core.types import Numeric


class TimelySource(Model):
    """One item from one time-limited source: an event box, an event's
    minigame, or the gem shop's Limited Specials.

    ``reference`` is the box's item id; empty for a minigame and the Limited
    Specials, which are one place each. ``when`` lists the event editions that
    gave it, or the Limited Specials periods that sold it by the day each
    started, oldest first; it is empty for a box only the current build holds.
    ``chance`` and ``quantity`` are the current build's where it gives the item,
    and otherwise the last edition's; a range or a chance that moves with a count
    is left empty rather than reduced to one figure.
    """

    item: str
    kind: SourceKind
    reference: str = ""
    #: The source's own name, where its row gives one: a Limited Special's
    #: purchase, which is often not the item's.
    name: str = ""
    when: list[str] = []
    chance: Numeric | None = None
    quantity: Numeric | None = None
    #: Whether the current build still hands the item out this way.
    available: bool
    #: True where the game picks the item from a family when it runs: a
    #: Limited Special selling a random wing names one of them.
    runtime: bool = False

    class Meta:
        match_on = "item"
        hide = ("reference",)

    def render(self) -> str:
        where = f" {self.reference}" if self.reference else ""
        return f"{self.item}: {self.kind}{where}" + ("" if self.available else " (no longer)")
