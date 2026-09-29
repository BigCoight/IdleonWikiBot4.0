"""One spelunking chapter and the bonuses it carries."""

from __future__ import annotations

from idleonwikibot.models.base import Model, held
from idleonwikibot.models.base import column as at
from idleonwikibot.models.common.scaling import Scaling
from idleonwikibot.models.types import Count, DisplayText, Numeric


class SpelunkingChapterBonus(Model):
    """One bonus line inside a chapter."""

    name: DisplayText = at(0)
    #: How the bonus grows with its level: the game's own function and the two
    #: arguments it takes. Gathered rather than spread across three fields,
    #: because what a coefficient means depends on the function beside it --
    #: `x2` is a rate under `add` and an interval under `intervalAdd`.
    #:
    #: **The columns beside it are not part of it.** Only columns 1, 2 and 3
    #: are the curve; the rest are something else the game writes on the same
    #: row. One of them is now named -- the wiki's table says what it is -- and
    #: the others stay as they are until something says what they are.
    scaling: Scaling | None = held(x1=1, x2=2, func=3)
    x3: Numeric = at(4)
    #: How many pages of the chapter this bonus needs. The wiki's own table
    #: prints it as *Required pages*, and agrees with this column on all
    #: twenty bonuses it lists.
    required_pages: Numeric = at(5)
    x5: Numeric = at(6)
    x6: Numeric = at(7)

    class Meta:
        width = 8
        match_on = "name"

    def render(self) -> str:
        return f"{self.name} ({self.scaling})"


class SpelunkingChapter(Model):
    """A chapter, keyed by the name the wiki gives it.

    `SpelunkChapters` is seven groups of bonus rows and nothing else -- the
    chapter names are not in the bundle. They come from
    `overrides/tables/spelunking_chapters.toml` rather than a list in code.
    """

    index: Count
    name: str
    bonuses: list[SpelunkingChapterBonus] = []

    class Meta:
        match_on = "name"

    def render(self) -> str:
        return f"{self.name}: {len(self.bonuses)} bonuses"
