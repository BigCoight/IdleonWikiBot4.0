"""The Hole's bell."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.common.level_curve import BonusCurved
from idleonwikibot.models._core.types import Count, DisplayText, Numeric


class BellAction(Model):
    """One thing the bell can be told to do: the bell screen's title and text
    for it, from the ``bell_actions`` code fact."""

    index: Count
    name: str
    description: str

    class Meta:
        match_on = "name"
        hide = ("index",)

    def render(self) -> str:
        return str(self.name)


class BellBonus(BonusCurved):
    """One bonus the bell can roll, and how much of it a level gives.

    `HolesInfo[59]` is a flat list read two at a time: a description then its
    per-level value. The pairing is the game's, not an assumption -- an odd
    trailing entry is reported rather than paired with nothing.
    """

    index: Count
    description: DisplayText
    value: Numeric

    class Meta:
        match_on = "index"
        hide = ("index",)

    def render(self) -> str:
        return f"{self.description} ({self.value})"

    #: ``level × HolesInfo[59][2t+1]`` (``Holes("BellBonuss")``).
    level_times: ClassVar[str] = "value"
