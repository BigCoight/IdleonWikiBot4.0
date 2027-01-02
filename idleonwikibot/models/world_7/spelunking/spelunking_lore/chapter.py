"""One spelunking chapter and the bonuses it carries."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.bonus_face import GivesASlotsCurve
from idleonwikibot.models._core.columns import column as at
from idleonwikibot.models._core.columns import held
from idleonwikibot.models._core.common.level_curve import BonusCurved
from idleonwikibot.models._core.common.scaling import Scaling
from idleonwikibot.models._core.term_row import KeyedByIndex, at_slot
from idleonwikibot.models._core.types import Count, DisplayText, Numeric


class SpelunkingChapterBonus(BonusCurved):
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
    #: `1` when the bonus is multiplied by the artifact bonus that boosts chapter
    #: bonuses.
    artifact_boosted: Numeric = at(4)
    #: How many pages of the chapter this bonus needs. The wiki's own table
    #: prints it as *Required pages*, and agrees with this column on all
    #: twenty bonuses it lists.
    required_pages: Numeric = at(5)
    #: The hue of the sparkles drawn when the bonus is bought.
    particle_hue: Numeric = at(6)
    #: Unread: nothing in the game reads column 7, which is `0`.
    unread_column_7: Numeric = at(7, asked=True)
    #: The chance a read tries this bonus, when the read reaches it: the reads
    #: try the bonuses last first. None for the first bonus, which is taken
    #: whenever the read reaches it.
    try_chance: Numeric | None = None
    #: The fewest pages a stack must hold for a read to raise this bonus.
    #: :attr:`required_pages`, except for the first bonus, whose column the
    #: game never checks: any stack it reads at all can raise it.
    least_pages: Count | None = None
    #: The chance one read raises this bonus, for a stack of at least each of
    #: the chapter's :attr:`SpelunkingChapter.thresholds`, in order.
    read_chances: list[Numeric] = []

    class Meta:
        width = 8
        match_on = "name"
        show = ("read_chances",)
        labels = {"required_pages": "Pages required", "least_pages": "Pages required to raise it"}
        follows = {"least_pages": ("required_pages",)}

    def render(self) -> str:
        return f"{self.name} ({self.scaling})"

    #: The bonus's scaling.
    scaled_by: ClassVar[str] = "scaling"


class SpelunkingChapter(GivesASlotsCurve, Model, KeyedByIndex):
    """A chapter, keyed by the name the game writes on its pages.

    `SpelunkChapters` is groups of bonus rows and nothing else; the name is read
    from the chapter's page item (`Chapter_One|'The_Fear_Within'`).
    """

    index: Count
    name: str
    bonuses: list[SpelunkingChapterBonus] = []
    #: The stack sizes at which a read's chances change: each bonus's
    #: :attr:`SpelunkingChapterBonus.least_pages`, distinct, ascending.
    thresholds: list[Count] = []

    class Meta:
        match_on = "name"
        hide = ("index",)
        follows = {"thresholds": ("bonuses",)}

    def render(self) -> str:
        return f"{self.name}: {len(self.bonuses)} bonuses"

    def term_text(self, slot: int | None) -> str:
        """The words of the chapter's bonus ``slot``."""
        return at_slot([one.name for one in self.bonuses], slot)

