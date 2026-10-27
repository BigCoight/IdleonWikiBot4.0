"""One level of the Rift, and one Rift bonus's opening level and description."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, Numeric


class RiftLevel(Model):
    """A Rift level as the Rift's rules give it, ``Rift[0]`` being one less.

    ``monster`` is the id ``RiftStuff("Mob")`` picks from ``RiftStuff[2]``,
    ``health`` is ``RiftStuff("mobHP")``, and ``task`` is the text
    ``RiftStuff[0]`` holds for the task ``RiftStuff("Task")`` names, with its
    progress mark ``{`` as the game writes it.
    """

    level: Count
    monster: str
    health: Numeric
    task: str

    class Meta:
        match_on = "level"

    def render(self) -> str:
        return f"{self.level}: {self.monster}"


class RiftBonusDetail(Model):
    """A Rift bonus, the Rift level it opens at, and the screen's description of it.

    ``opens_at`` is the first level at which ``RiftStuff("riftBonus", index)``
    is 1, counted as the levels above are. ``description`` is None for a bonus
    whose screen draws only the player's progress.
    """

    index: Count
    name: str
    opens_at: Count
    description: str | None = None

    class Meta:
        match_on = "name"
        hide = ("index",)

    def render(self) -> str:
        return f"{self.name}: level {self.opens_at}"
