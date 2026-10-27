"""One reward of the Pen Pals trapping minigame."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, Numeric


class PenPalsBonus(Model):
    """One entry of `RANDOlist[59]`: a bonus and the score that earns it.

    The `TrapMGbonus` rule returns entry *t* once the best score reaches
    `25 * (t + 1)`. **Which statistic each entry raises is not in the table**;
    the consumers of each *t* name it, and the wiki's labels are its own.
    """

    index: Count
    #: The best score needed: `25 * (index + 1)`.
    score: Count
    amount: Numeric

    class Meta:
        match_on = "index"
        hide = ("index",)

    def render(self) -> str:
        return f"{self.score}: {self.amount}"
