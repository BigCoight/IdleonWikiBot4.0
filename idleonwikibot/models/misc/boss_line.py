"""One line a boss says."""

from __future__ import annotations

from idleonwikibot.models.base import Model
from idleonwikibot.models.types import Count, DisplayText


class BossLine(Model):
    """One line of a boss's dialogue list.

    `boss` is the speaker the game passes to its dialogue box, and `group` names
    the list the line came from. Characters such as `^`, `\` and `|` are glyphs
    the game's font draws; they are kept, because which picture each one is has
    not been established.
    """

    boss: str
    group: str
    #: Position in the game's list; empty entries keep their positions.
    index: Count
    text: DisplayText

    class Meta:
        match_on = "index"

    def render(self) -> str:
        return str(self.text)
