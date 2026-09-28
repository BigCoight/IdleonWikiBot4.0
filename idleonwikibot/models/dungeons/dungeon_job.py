"""One job of the Glacial Basement dungeon."""

from __future__ import annotations

from idleonwikibot.models.base import Model
from idleonwikibot.models.base import column as at
from idleonwikibot.models.types import Count, DisplayText, Flag


class DungeonJob(Model):
    """One row of `Dungeon3Jobs`: a task the party is set, and how much of it.

    The game picks a job at random, avoiding the last five, and draws
    `progress / required_amount`. `{` in the description is replaced by the
    seconds left.
    """

    #: The row position; the job's icon is `Dung3Job<index>.png`.
    index: Count
    description: DisplayText = at(0)
    required_amount: Count = at(1)
    #: Unlabelled: `0` in all 18 rows, and no read of it was found.
    x1: Count = at(2)
    #: When set, the job's progress returns to zero when the job ends; otherwise
    #: meeting the requirement subtracts it from the progress.
    clears_progress: Flag = at(3)

    class Meta:
        width = 4
        match_on = "index"

    def render(self) -> str:
        return f"{self.description} ({self.required_amount})"
