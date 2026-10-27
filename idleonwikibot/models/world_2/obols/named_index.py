"""A name the game stores only as a position in a list."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, DisplayText


class NamedIndex(Model):
    """One entry of a table that is a bare list of names.

    The game stores the *number* everywhere else and ships the word only here,
    so the position is the identity and the name is what it means. Both are
    kept: a save or another table points at the index, and nothing else in the
    export can turn that number back into a word.
    """

    #: Position in the list. This is the value other tables and the save hold.
    index: Count
    name: DisplayText

    class Meta:
        match_on = "index"
        hide = ("index",)

    def render(self) -> str:
        return f"{self.index}: {self.name}"
