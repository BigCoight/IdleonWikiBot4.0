"""One of the Rift's tasks."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, DisplayText, Numeric


class RiftTask(Model):
    """What one Rift level asks for, and the levels that ask it.

    The section holds this as three parallel lists and the game reads all
    three together::

        Task          = RiftStuff[4][ save.Rift[0] % 100 ]
        the text      = RiftStuff[0][Task]
        RiftCompleted = save.Rift[1] >= RiftStuff[5][Task]

    -- so the fifth list says which task a rift level runs, the first holds its
    wording and the sixth the number that finishes it. ``levels`` is the fifth
    list read the other way round, which loses nothing: each of the 100 levels
    runs exactly one of these tasks.

    ``{`` in the description is the game's own placeholder for the player's
    progress so far, and is left in.
    """

    #: The number the fifth list holds.
    id: Count
    description: DisplayText
    #: What ``save.Rift[1]`` must reach for the task to be complete.
    requirement: Numeric
    #: Rift levels that run this task, lowest first.
    levels: list[Count]

    class Meta:
        match_on = "id"
        hide = ("id",)

    def render(self) -> str:
        return f"{self.id}: {self.description}"
