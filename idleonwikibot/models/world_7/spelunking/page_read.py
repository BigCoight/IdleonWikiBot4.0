"""How many lore levels one read of a stack of pages gives, by stack size."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count


class PageReadLevels(Model):
    """One count of levels a read can give, and the stacks that give it.

    ``Spelunk("PageReadingLVgains", stack)`` is ``floor((1 + log2(stack / 100) +
    3 * getLOG(stack / 100) + random) * (1 + ChapterBonus / 100))``: a stack gives
    the curve's whole part or one more, the draw deciding. ``can_from`` is the
    fewest pages whose read can give ``levels``; ``always_from`` the fewest whose
    read always gives at least that many, None past the limit the rows run to.
    Both with no chapter bonus to the levels.

    ``past_cap`` marks a count no single inventory stack can reach: the stack
    cap is the most one stack holds, and only the Red Jellyfish's running total
    of pages read (not held in a stack) goes past it.
    """

    levels: Count
    can_from: Count
    always_from: Count | None = None
    past_cap: bool = False

    class Meta:
        match_on = "levels"

    def render(self) -> str:
        return f"{self.levels} levels: from {self.can_from} pages, always from {self.always_from}"
