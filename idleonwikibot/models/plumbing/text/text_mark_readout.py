"""What the marks in a section's text stand for."""

from __future__ import annotations

from enum import StrEnum

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count


class MarkVerdict(StrEnum):
    """What was decided about one mark.

    Four, and the fourth is the one nobody expects. A mark character inside the
    game's own sentence is not always a mark: `DungeonTraitRepo` writes ``~``
    for *and*, and a dialogue line ends in ``#`` as a flourish. Left to the
    default those would be filled with a placeholder, which is a wrong answer
    that looks like a careful one.
    """

    #: A page can carry the number. The value is the expression, in the game's
    #: own marks.
    Says = "says"
    #: Only a save has the number. The value is why, in a sentence.
    Unsayable = "unsayable"
    #: The number is in the row's own columns, and how to write it is the
    #: page's business -- as ``{`` always is. The value names the column.
    Presentation = "presentation"
    #: The character is the game's own text and not a substitution at all. The
    #: value says what it is.
    NotAMark = "not_a_mark"


class TextMarkReading(Model):
    """One mark, and what it stands for where it was read.

    **Neither guessed nor blank.** A mark whose number comes out of the save is
    written down as unsayable with the reason, so that it reads as settled
    rather than as something nobody has got to yet.
    """

    #: Which of the game's marks, e.g. ``"$"``.
    mark: str
    #: What was decided.
    verdict: MarkVerdict
    #: The expression, the reason, or the column -- whichever :attr:`verdict`
    #: calls for.
    value: str
    #: The bundle expression this was read off, quoted.
    source: str = ""
    #: Which occurrence of the mark in the row's text, from 1. Only on a
    #: reading that is about one row; a section's reading covers every one.
    occurrence: Count = 0
    #: How many rows of the column carry this mark in this capture, where the
    #: reading covers a whole column. The declaration's number is a ceiling
    #: checked against the section, so a patch that adds rows carrying the mark
    #: is caught rather than quietly covered; an older capture carries fewer.
    covers: Count = 0

    class Meta:
        match_on = "mark"
        hide = ("source",)

    def render(self) -> str:
        where = f"{self.mark}{self.occurrence or ''}"
        return f"{where} {self.verdict}: {self.value}"


class TextMarkReadout(Model):
    """One column of one section, and the readings of the marks in it.

    A reading covers the whole column; a row whose sentence the column's reading
    does not fit carries its own. That is the shape the game's own code has --
    ``ShopUpgBonus`` computes every row the same way and then adjusts four
    indices, and ``Grid_Bonus`` eight -- and a file that could only speak per
    row had to repeat one sentence twenty-six times to say what `SummonUPG`
    does once.

    :attr:`named` is carried beside :attr:`row` on a row's own reading so that a
    patch inserting a row is caught: the reading is refused rather than
    published against whatever now sits at that position.
    """

    #: How this reading is addressed: ``"SpelunkUpg[12]"`` for a whole column,
    #: ``"SpelunkUpg[38][12]"`` for one row of it. The identity, because a
    #: column's reading has no name to be known by and a row's name is only
    #: unique inside its own section.
    at: str
    #: The game's own section name, e.g. ``"SpelunkUpg"``.
    section: str
    #: Which column of a row this is about.
    column: Count
    #: The row this is about, by the address an entry writes it with -- ``"38"``
    #: in a flat section, ``"2:1"`` in a nested one. Empty where the reading
    #: covers the whole column.
    row: str = ""
    #: What the row is called, on a row's own reading. Empty on a column's.
    named: str = ""
    #: The marks settled here. A mark with no reading anywhere prints as
    #: unfillable.
    readings: list[TextMarkReading] = []

    class Meta:
        match_on = "at"
        hide = ("row",)

    def render(self) -> str:
        named = f" {self.named}" if self.named else ""
        return f"{self.at}{named}: {len(self.readings)} mark(s)"
