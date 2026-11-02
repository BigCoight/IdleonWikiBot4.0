"""One spelunking elixir."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.term_row import TermKey, WordsInDescription
from idleonwikibot.models._core.types import Count, DisplayText, Numeric


class SpelunkingElixir(Model, WordsInDescription):
    """An elixir's effect and the number that fills it in.

    Two entries of the ragged ``Spelunky`` array describe the twelve between
    them: the sentences and the quantities, in step. Neither is a row of its own,
    so the position is what pairs them and the repository fills :attr:`position`
    in rather than reading it from a column.

    **The game has not named these.** Entry 1 holds twelve copies of ``Name0``,
    which is a slot with nothing in it, so there is no name to publish and none
    is invented. An elixir is identified by its position, which is also how the
    wiki's own pictures are numbered.

    ``{`` in the description is where the quantity goes, and ``@`` is a line
    break, both as everywhere else in the game's text. The description is kept
    with the mark still in it: putting the number in is presentation, and a page
    that wants the sentence whole and a page that wants the two apart both get
    what they need.
    """

    #: Which elixir this is, from 1. The identity, since the game gives no name.
    position: Count
    description: DisplayText
    #: What fills the ``{`` in the description. Zero on the one elixir whose
    #: sentence has no mark in it -- the joke one, whose label says it has no
    #: label.
    quantity: Numeric

    class Meta:
        match_on = "position"
        hide = ("position",)

    def render(self) -> str:
        return f"{self.position}: {self.description}"

    def term_keys(self) -> list[tuple[TermKey, int | None]]:
        """The key a stat formula's term finds the row by: its ``position``."""
        return [(self.position, None)]
