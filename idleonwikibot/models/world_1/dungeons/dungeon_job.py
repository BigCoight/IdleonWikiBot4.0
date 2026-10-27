"""One job of the Glacial Basement dungeon."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.columns import column as at
from idleonwikibot.models._core.types import Count, DisplayText, Flag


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
    #: Unread: nothing in the game reads column 2, which is `0` in all 18 rows.
    unread_column_2: Count = at(2, asked=True)
    #: When set, the job's progress returns to zero when the job ends; otherwise
    #: meeting the requirement subtracts it from the progress.
    clears_progress: Flag = at(3)

    class Meta:
        width = 4
        match_on = "index"
        hide = ("index",)

    def render(self) -> str:
        return f"{self.description} ({self.required_amount})"
