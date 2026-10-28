"""One Posty Note of the Research screen."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.columns import column
from idleonwikibot.models._core.types import Count, DisplayText, Numeric


class ResearchPostyNote(Model):
    """A Posty Note: what it unlocks, and where the screen draws it.

    The text is ``Research[6]``; the positions are ``Research[2]``, one
    comma-separated string per note, in step with it. The columns below are
    that string's.

    The Research level that unlocks note *i* is not in the data: the game's
    ``PostyNotesOwned`` rule grants one note per ten Research levels, read from
    the code into :attr:`research_level` (``facts.world_7.research.posty_notes``).
    """

    #: The position in ``Research[6]``, from 0. The note's picture is
    #: ``ResPosty<index>``.
    index: Count
    description: DisplayText
    #: Where the note's picture is attached before it moves.
    start_x: Numeric = column(0)
    start_y: Numeric = column(1)
    #: The angle the note's picture comes to rest at: it is set to -14 times
    #: this and spun to it.
    angle: Numeric = column(2)
    #: Where the note's picture moves to.
    x: Numeric = column(3)
    y: Numeric = column(4)
    #: The Research level the note arrives at; ``None`` where the code was not read.
    research_level: Numeric | None = None

    class Meta:
        width = 5
        match_on = "index"
        hide = ("index",)

    def render(self) -> str:
        return str(self.description)
