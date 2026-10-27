"""One of the Rift's rewards."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.columns import column
from idleonwikibot.models._core.types import Count, DisplayText


class RiftBonus(Model):
    """A reward the Rift unlocks, and where it is drawn.

    The second list of ``RiftStuff`` is one flat run of five values per bonus.
    The game walks it in fives -- ``RiftStuff[1].length / 5`` -- placing an
    actor at ``(RiftStuff[1][5i], RiftStuff[1][5i+1])`` and drawing
    ``RiftStuff[1][5i+2]`` beside it, which is what names these three columns.

    The remaining two of each five are the game's own ``Filler`` on every bonus,
    so they are not declared.
    """

    #: Which of the thirteen this is, counting from 0.
    index: Count
    x: Count = column(0)
    y: Count = column(1)
    name: DisplayText = column(2)

    class Meta:
        width = 3
        match_on = "name"
        hide = ("index",)

    def render(self) -> str:
        return f"{self.index}: {self.name}"
