"""One spelunking chapter and the bonuses it carries."""

from __future__ import annotations

from idleonwikibot.models.base import Model
from idleonwikibot.models.base import column as at
from idleonwikibot.models.types import Count, DisplayText, Numeric


class ChapterBonus(Model):
    """One bonus line inside a chapter."""

    name: DisplayText = at(0)
    x1: Numeric = at(1)
    x2: Numeric = at(2)
    #: `add` or `decay` -- how the bonus scales. The game's own word.
    scaling: DisplayText = at(3)
    x3: Numeric = at(4)
    x4: Numeric = at(5)
    x5: Numeric = at(6)
    x6: Numeric = at(7)

    class Meta:
        width = 8
        leaf = True
        match_on = "name"

    def render(self) -> str:
        return f"{self.name} ({self.scaling})"


class SpelunkingChapter(Model):
    """A chapter, keyed by the name the wiki gives it.

    `SpelunkChapters` is seven groups of bonus rows and nothing else -- the
    chapter names are not in the bundle. They come from
    `overrides/spelunking_chapters.toml`, where 3.0 held them as a list in code.
    """

    index: Count
    name: str
    bonuses: list[ChapterBonus] = []

    class Meta:
        match_on = "name"

    def render(self) -> str:
        return f"{self.name}: {len(self.bonuses)} bonuses"
