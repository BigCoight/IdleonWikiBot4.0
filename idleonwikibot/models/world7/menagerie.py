"""The Luminous Menagerie: its missions, unlocks, boosts and ranks."""

from __future__ import annotations

from idleonwikibot.models.base import Model
from idleonwikibot.models.types import Count, DisplayText, Numeric


class MenagerieMission(Model):
    """A mission, in the game's order (``Research[52..55]``).

    Each claim adds one Shell and raises the requirement: claimed ``n``
    times, the mission asks ``base + step * n`` of ``unit``.
    """

    #: The place in the game's order, from 0: the mission shows once the
    #: missions shown pass it.
    position: Count
    #: ``{`` is the requirement; ``$`` the same counted in digits.
    text: DisplayText
    base: Numeric
    step: Numeric
    unit: DisplayText

    class Meta:
        match_on = "position"
        title = "text"

    def render(self) -> str:
        return str(self.text)


class MenagerieUnlock(Model):
    """A one-time purchase, in the game's order (``Research[56]``, ``[62]``)."""

    position: Count
    #: The game's text, without the ``?`` button the screen draws after it.
    text: DisplayText
    #: What hovering the ``?`` button shows; None where it has none.
    hover: DisplayText | None = None
    #: The Lumi it costs, as the screen shows it.
    cost: Numeric
    #: The Menagerie Rank it opens at.
    rank: Count
    #: For a text with ``$`` (a chance written "1 in $"): the N, before Drop
    #: Rarity and before any Omega Ball the player has (``OmegaArcBallChance``).
    odds: Numeric | None = None

    class Meta:
        match_on = "position"
        title = "text"

    def render(self) -> str:
        return str(self.text)


class MenagerieBoost(Model):
    """An upgradable bonus, in the game's order (``Research[57]``, ``[58]``).

    ``{`` is ``per_level`` times the level; ``}`` is ``1 + that / 100``.
    """

    position: Count
    text: DisplayText
    per_level: Numeric
    rank: Count
    #: What the cost is multiplied by a level, beside its other terms.
    growth: Numeric
    #: The next level's Lumi cost at level ``L``, in the calculator's language.
    cost_formula: str
    #: The first level's Lumi cost, as the screen shows it.
    first_cost: Numeric

    class Meta:
        match_on = "position"
        title = "text"

    def render(self) -> str:
        return str(self.text)


class MenagerieRank(Model):
    """A Menagerie Rank: the Shells it takes to leave it, and what is open there."""

    rank: Count
    #: The Shells the next rank takes.
    shells: Count
    #: The Shells spent reaching this rank from rank 0.
    total_shells: Count
    #: The unlocks and boosts open at this rank.
    unlocks: Count
    boosts: Count

    class Meta:
        match_on = "rank"

    def render(self) -> str:
        return f"Rank {self.rank}"
