"""The Hole's bell."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.columns import column
from idleonwikibot.models._core.common.level_curve import BonusCurved
from idleonwikibot.models._core.term_row import KeyedByIndex, WordsInDescription
from idleonwikibot.models._core.types import Count, DisplayText, Numeric


class BellAction(Model):
    """One thing the bell can be told to do: the bell screen's title and text
    for it, from the ``bell_actions`` code fact."""

    index: Count
    name: str
    description: str

    @classmethod
    def screened(cls, index: int, name: str, text: str, ring: str) -> BellAction:
        """An action as the bell screen writes it: the text's ``{`` as the levels a ring gives, and its ``}``,
        the clean's chance, which moves with the methods unlocked, left out."""
        return cls(index=index, name=name, description=text.replace("{", ring).replace("}", ""))

    class Meta:
        match_on = "name"
        hide = ("index",)

    def render(self) -> str:
        return str(self.name)


class BellBonus(BonusCurved, WordsInDescription, KeyedByIndex):
    """One bonus the bell can roll, and how much of it a level gives.

    `HolesInfo[59]` is a flat list read two at a time: a description then its
    per-level value. The pairing is the game's, not an assumption -- an odd
    trailing entry is reported rather than paired with nothing.
    """

    index: Count
    description: DisplayText = column(0)
    value: Numeric = column(1)

    class Meta:
        match_on = "index"
        hide = ("index",)

    def render(self) -> str:
        return f"{self.description} ({self.value})"

    #: ``level × HolesInfo[59][2t+1]`` (``Holes("BellBonuss")``).
    level_times: ClassVar[str] = "value"
