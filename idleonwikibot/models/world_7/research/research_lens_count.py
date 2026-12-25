"""What gives a player each Research lens, and how many of it a player can hold."""

from __future__ import annotations

from enum import StrEnum

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, DisplayText


class LensGiver(StrEnum):
    """What a lens comes from."""

    GRID = "grid"
    EVENT_SHOP = "event_shop"
    OPPONENT = "opponent"
    COMPANION = "companion"
    SUSHI = "sushi"
    LEVEL = "level"


class LensTerm(Model):
    """One term of a lens's count: what gives it, and its number there (a Research level's own)."""

    giver: LensGiver
    number: int


class LensCount(Model):
    """One lens's count: its type (`ResearchMagnifierRepo`'s key), how many every player holds, and its terms."""

    type: int
    base: int
    sources: list[LensTerm]


class ResearchLensCounts(Model):
    """The ``research_lens_sources`` record: each lens's count, and the most lenses the code counts in all."""

    most: int
    lenses: list[LensCount]


class LensSource(Model):
    """One thing that gives a lens: what it is, how many it gives each time and how many times at its most."""

    giver: LensGiver
    #: Its key in its own repository.
    key: str
    name: DisplayText
    #: The Research level it is given at, for a level's.
    level: Count | None = None
    each: Count
    times: Count
    #: Whether a player can have it yet.
    reached: bool
    #: A grid square's own text, its marks kept: ``|`` the lenses it gives, ``{`` its other bonus.
    words: DisplayText | None = None

    @property
    def most(self) -> int:
        """How many it gives at its most."""
        return self.each * self.times

    class Meta:
        match_on = "name"
        title = "name"
        hide = ("key", "giver", "words")

    def render(self) -> str:
        return f"{self.name}: {self.most}"


class ResearchLensSources(Model):
    """One lens and everything that gives it. ``total`` counts the sources a player can have."""

    index: Count
    lens: DisplayText
    #: How many every player holds.
    base: Count
    total: Count
    sources: list[LensSource]

    class Meta:
        match_on = "index"
        title = "lens"
        hide = ("index",)
        show = ("sources",)

    def render(self) -> str:
        return f"{self.lens}: {self.total}"
