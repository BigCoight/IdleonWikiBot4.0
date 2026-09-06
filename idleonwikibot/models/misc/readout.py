"""What the marks in one row's description stand for."""

from __future__ import annotations

from idleonwikibot.models.base import Model
from idleonwikibot.models.types import Count


class MarkReading(Model):
    """One mark in one description, and what a page fills it with.

    Exactly one of :attr:`says` and :attr:`unsayable` carries anything.
    **Neither is a guess and neither is blank**: a mark whose number comes out
    of the save is written down as unsayable with the reason, so that it reads
    as settled rather than as a row nobody has got to yet.
    """

    #: Which of the game's marks, e.g. ``"$"``.
    mark: str
    #: Which occurrence of that mark in the row's description, from 1. Counted
    #: in the column the game ships, not in what a page prints.
    occurrence: Count = 1
    #: The value, written in the game's own marks -- ``"20 + {"``. ``{`` stays a
    #: mark because how a page writes a per-level bonus is the page's business.
    says: str = ""
    #: Why a page can never fill this one. Empty where :attr:`says` is set.
    unsayable: str = ""
    #: The bundle expression this was read off, quoted.
    source: str = ""

    class Meta:
        match_on = "mark"

    def render(self) -> str:
        return f"{self.mark}{self.occurrence} -> {self.says or self.unsayable}"


class Readout(Model):
    """One row of one section, and the readings of the marks in it.

    Keyed by section and row, because that is how the game addresses the row.
    :attr:`named` is carried as well as the row number so that a patch inserting
    a row is caught: the reading is refused rather than published against
    whatever now sits at that position.
    """

    #: The game's own section name, e.g. ``"SpelunkUpg"``.
    section: str
    #: The row's position in the section, from 0.
    row: Count
    #: What the row is called, as the game's own name column has it.
    named: str
    #: The marks in this row's description that somebody has settled. A mark
    #: with no reading here prints as unfillable.
    readings: list[MarkReading] = []

    class Meta:
        match_on = "named"

    def render(self) -> str:
        return f"{self.section}[{self.row}] {self.named}: {len(self.readings)} marks"
