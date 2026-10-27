"""What one carry-capacity bag carries."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, DisplayText


class CarryCapacityBag(Model):
    """One bag slot, and the item kinds its capacity governs.

    The section is one list per bag rather than a table of rows, so the position
    is the identity: every carry-capacity number the game holds is stored
    against this index, and this list is the only thing that says which kinds of
    item it covers.

    Two bags name the same kinds -- ``Monster Parts`` and ``Smithing Production
    Items`` appear at index 3 and again at index 8. That is the game's own data,
    not a duplicate to fold away, so both are kept and the index stays the key.
    """

    index: Count
    #: What this bag carries, in the order the game lists it.
    carries: list[DisplayText]

    class Meta:
        match_on = "index"
        hide = ("index",)

    def render(self) -> str:
        return f"{self.index}: {', '.join(self.carries)}"
