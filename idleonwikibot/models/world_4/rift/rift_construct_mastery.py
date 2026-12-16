"""One line of Construct Mastery in the Rift."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.bonus_face import BonusFace
from idleonwikibot.models._core.types import Count, DisplayText


class RiftConstructMastery(Model):
    """What Construct Mastery grants at one total construction level.

    Two lists the Rift builds for itself (``_GenINFO[112]`` and ``[113]``),
    drawn as they stand.
    """

    #: The line, from 0.
    line: Count
    #: The total level at which the line is granted.
    level_required: Count
    bonus: DisplayText

    class Meta:
        match_on = "line"

    def render(self) -> str:
        return f"{self.level_required}: {self.bonus}"

    def bonus_face(self, slot: int | None, text: str) -> BonusFace:
        """A line by the total level it is granted at."""
        return BonusFace(name=str(self.level_required), text=text)
