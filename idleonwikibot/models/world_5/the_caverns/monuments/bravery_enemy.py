"""A foe of the Bravery monument."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, DisplayText


class BraveryEnemy(Model):
    """The foe a Bravery wave sends, and what it says.

    `HolesInfo[33]` names the foe of each wave and `HolesInfo[34]` holds its
    line. The line list is one longer than the names: past the names the game
    computes a foe's name in code (``;]_BORED_GAMER_`` and a number), and past
    the lines it repeats the last.
    """

    #: The wave, from 0.
    wave: Count
    #: `HolesInfo[33][wave]`, or `None` where the game computes the name.
    name: DisplayText | None
    #: `HolesInfo[34][wave]`, or `None` past the end of that list.
    line: DisplayText | None

    class Meta:
        match_on = "wave"

    def render(self) -> str:
        return str(self.name)
