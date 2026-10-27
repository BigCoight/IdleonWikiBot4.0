"""One upgrade of the Hoops or Darts minigame."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, DisplayText


class MinigameUpgrade(Model):
    """A minigame upgrade: its text, and where its level is kept.

    The text's ``{`` is the upgrade's level, read from
    ``OptionsListAccount[level_slot]``; a ``}`` is filled from the same level
    by the screen's own arithmetic.
    """

    minigame: str
    index: Count
    text: DisplayText
    level_slot: Count

    def render(self) -> str:
        return f"{self.minigame} {self.index}: {self.text}"

    class Meta:
        hide = ("index", "level_slot")
