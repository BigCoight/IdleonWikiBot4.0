"""One of Gaming's levelled upgrades: an import, the Acorn Shop, King Rat, Mutate, the Bog Log."""

from __future__ import annotations

from enum import StrEnum

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.common.level_curve import BonusCurved
from idleonwikibot.models._core.cost import Cost
from idleonwikibot.models._core.term_row import TermRead
from idleonwikibot.models._core.types import Count


class GamingShopReading(StrEnum):
    """Which of Gaming's shops a stat formula's term reads, by the shop the game files an upgrade under."""

    IMPORT = "import"
    ACORN = "acorn"
    RAT = "rat"
    MUTATE = "mutate"


class GamingShopUpgrade(BonusCurved, Model):
    """An upgrade's bonus and price as formulas of its level ``L``.

    ``shop`` is ``import`` (the nine imports, by their place), ``acorn`` (the
    Autumn Squirrel's three upgrades), ``rat`` (King Rat of Olde's three),
    ``mutate`` (the Mutation screen's one upgrade) or ``log`` (the Bog Log's
    multiplier, whose level is the highest round reached), ``snail`` and ``crown`` (their numbers),
    or one of the bits multipliers the game reads from a save value: ``nugget`` (the biggest gold
    nugget), ``palette`` (whether the Palette screen is on), ``poing`` (the high score), ``crowns``
    (the crowns found) and ``logbook`` (the sprout species discovered). The formulas are
    plain arithmetic of ``L`` (``pow``, ``max``, ``floor``, ``jsround``), run
    from the game's own branch of ``GamingStatType``.

    The game names none of the shop upgrades: ``name`` is the import's name with
    the upgrade's number, ``Autumn Squirrel (Upgrade 2)``.
    """

    shop: str
    #: Its place in its shop, from 0.
    index: Count
    name: str
    #: The game's words for the bonus, ``{`` where the amount is written; ""
    #: where the screen draws none.
    text: str = ""
    bonus_formula: str
    #: What the next level costs at level ``L``; "" where nothing is bought.
    cost_formula: str = ""

    class Meta:
        match_on = "name"
        hide = ("index",)
        costs = (Cost(
            held="cost_formula",
        ),)

    def render(self) -> str:
        return f"{self.name}: {self.bonus_formula}"

    def term_read(self, reading: str) -> TermRead | None:
        """The upgrade by its index, where it is the named shop's."""
        if self.shop != GamingShopReading(reading).value:
            return None
        return TermRead(keys=[(self.index, None)], words=[str(self.text)])
