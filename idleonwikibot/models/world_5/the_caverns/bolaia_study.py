"""One cavern Bolaia can study."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.term_row import KeyedByIndex
from idleonwikibot.models._core.types import Count, DisplayText, Numeric


class BolaiaStudy(Model, KeyedByIndex):
    """A cavern Bolaia can study, and what each study level gives there.

    Three `HolesInfo` entries by position: the cavern's name (`[68]`), the
    bonus text (`[69]`) and the value per level (`[70]`), which
    ``StudyBolaiaBonuses`` multiplies by the study level -- except study 3,
    ``min(32, 12 + level * value)``, and study 9, ``50 + level * value``.
    ``{`` in the text is the bonus, ``}`` ``1 + bonus / 100``. The game names a
    cavern it has not made ``BRUH``; the text list is shorter than the other
    two, so those rows have no text.
    """

    #: The cavern's position, from 0.
    index: Count
    cavern: DisplayText
    #: `HolesInfo[69][index]`, or `None` past the end of that list.
    description: DisplayText | None
    #: `HolesInfo[70][index]`, or `None` past the end of that list.
    bonus_per_level: Numeric | None

    class Meta:
        match_on = "index"
        hide = ("index",)

    def render(self) -> str:
        return str(self.cavern)

    def row_label(self) -> str:
        """The cavern studied: two studies of one name are told apart by it."""
        return str(self.cavern)

    def term_text(self, slot: int | None) -> str:
        """The words a stat formula's term reads of the row: its ``description``."""
        return "" if self.description is None else str(self.description)


