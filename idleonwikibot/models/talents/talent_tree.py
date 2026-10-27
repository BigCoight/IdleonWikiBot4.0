"""One class's talent tab."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models.talents.talent import Talent


class TalentTree(Model):
    """The talents one class or special tab offers, in the order shown.

    **The tab carries the talents themselves.** It held their ids, which is
    smaller and is what a reader cannot use: a changelog of a tab then reads
    ``1) 0 · 2) 1 · 3) 8``, and a number is not a talent. A tab is also the
    only place a talent is reachable from -- of `TalentRepo`'s 680, the 33 tabs
    lay out 428, and of the 252 they do not, 221 have no name at all.

    The cost is real and is the reason it was the other way round: a talent on
    two tabs is two copies, so a change to it is reported on both. 33 tabs lay
    out 495 slots over 428 distinct talents, which is 67 slots that repeat.
    """

    name: str
    #: Which tab this is: a class tab or one of the special ones. The five
    #: ``Special Talent`` tabs are the game's own, and all five are built.
    special: bool = False
    #: The talents in the order the tab lays them out. A slot the game leaves
    #: empty is left out rather than carried as a talent that does not exist.
    talents: list[Talent] = []

    class Meta:
        match_on = "name"

    def render(self) -> str:
        return f"{self.name}: {len(self.talents)} talents"
