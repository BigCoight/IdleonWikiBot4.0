"""One character slot and the family level that opens it."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count


class CharacterSlot(Model):
    """One entry of `NewCharLvReq`.

    The creation screen reads `NewCharLvReq[slot + 6 * page + CharSlotsMTX]`
    against the family's summed class levels, so entry *n* is the total family
    level at which the *(n + 1)*th character can be made, before the gem-shop
    slots shift the index. The average character level the wiki shows beside it
    is the wiki's own division.

    `99999` on entries 11-22 is the game's "never" and is published as `None`:
    it is not a level anybody reaches. Entries 23 onward are read only once
    bought slots shift the index; what each one gates is asked, not assumed.
    """

    index: Count
    #: Total family level needed, or `None` where the game writes its "never".
    family_level_required: Count | None

    class Meta:
        match_on = "index"
        hide = ("index",)

    def render(self) -> str:
        needs = "never" if self.family_level_required is None else self.family_level_required
        return f"slot {self.index + 1}: {needs}"
