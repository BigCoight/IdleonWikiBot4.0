"""The Luminous Menagerie: its missions, unlocks, boosts and ranks."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.bonus_face import BonusFace, counted
from idleonwikibot.models._core.common.level_curve import LevelCurve
from idleonwikibot.models._core.cost import Cost
from idleonwikibot.models._core.term_row import WordsInText
from idleonwikibot.models._core.types import Count, DisplayText, Numeric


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
        hide = ("position",)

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
        hide = ("position",)

    def render(self) -> str:
        return str(self.text)


class MenagerieBoost(Model, WordsInText):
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
        hide = ("position",)
        costs = (Cost(
            held="cost_formula", currency="Lumi", repeats=("growth", "first_cost"),
        ),)

    def render(self) -> str:
        return str(self.text)

    def bonus_face(self, slot: int | None, text: str) -> BonusFace:
        """A boost by its place, from 1, and its bonus a level."""
        return BonusFace(name=str(self.position + 1), text=text, curve=counted(LevelCurve.per_level(self.per_level)))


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


class MenagerieJelly(Model):
    """A side jellyfish of the Menagerie, in the game's order (side jelly 1 to 6).

    ``colour`` and ``words`` are as its screen's banner prints them
    (``MenaJellyBG<n - 1>.png``); ``unlock`` and ``rank`` are the unlock that
    lets it out and the Lumi Rank that opens that unlock. ``box`` is its
    calculator where it has one: a label for the number typed and each output's
    label and formula of it (``L``), in the calculator's language.
    """

    number: Count
    colour: str
    words: str
    unlock: Count
    rank: Count
    box_label: str | None = None
    box_outputs: list[list[str]] | None = None
    #: The Red Jellyfish's re-reading, from the code (``red_jelly_reread``): its
    #: divisor, the random spread and the most re-reads a chapter gets, and the
    #: chance of each try a re-read makes down a chapter's bonuses.
    reread_divisor: Numeric | None = None
    reread_spread: Numeric | None = None
    reread_most: Count | None = None
    reread_power: Numeric | None = None
    reread_tries: list[Numeric] | None = None

    class Meta:
        match_on = "number"
        title = "colour"

    def render(self) -> str:
        return f"{self.colour} Jellyfish"


class MenagerieJellyPanel(Model):
    """One of a jellyfish's purchases or upgrades, as its screen lists them.

    ``text`` is the screen's words; ``{`` is the bonus a level (``per_level``,
    from ``base``) and ``}`` the same as a multiplier. ``cost_formula`` is the
    next level's cost at level ``L``, paid in ``cost_unit`` (coins where it is
    "coins").
    """

    jelly: str
    position: Count
    name: str
    text: str
    per_level: Numeric | None = None
    base: Numeric | None = None
    cost_formula: str | None = None
    first_cost: Numeric | None = None
    cost_unit: str | None = None
    #: The most levels the screen sells, where it caps them.
    max_level: Count | None = None

    class Meta:
        match_on = "name"
        title = "name"
        hide = ("position",)
        costs = (Cost(
            held="cost_formula", currency="{cost_unit}", levels="max_level", repeats=("first_cost",),
        ),)

    def render(self) -> str:
        return f"{self.jelly}: {self.name}"

    def bonus_face(self, slot: int | None, text: str) -> BonusFace:
        """A purchase by its jellyfish and name, its bonus a level where it has one."""
        curve = counted(LevelCurve.per_level(self.per_level)) if self.per_level is not None else None
        return BonusFace(name=f"{self.jelly} Jellyfish: {self.name}", text=text, curve=curve)
