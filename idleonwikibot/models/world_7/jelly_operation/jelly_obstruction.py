"""One of the Jelly Operator's obstructions."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.bonus_face import GivesItsAmount
from idleonwikibot.models._core.term_row import WordsInBonus
from idleonwikibot.models._core.types import Count, DisplayText, Numeric


class JellyObstruction(GivesItsAmount, Model, WordsInBonus):
    """An obstruction, in the order they are operated on, and what removing it gives.

    ``Research[45]``, ``[46]`` and ``[47]`` run one entry per obstruction,
    indexed by the place in the fight order: ``Research[7][9]``, the count
    removed so far, is the one operated on next, and ``RoG_BonusQTY(t)`` pays
    ``Research[47][t]`` once that count passes ``t``.

    HP, the time limit and the kill interval are not carried: the game computes
    them from the position (``JellyRules``).
    """

    #: The place in the fight order, from 0.
    position: Count
    name: DisplayText
    #: What removing it grants, for the rest of the game. ``{`` is the amount,
    #: rounded; ``}`` is ``1 + amount / 100`` as a multiplier.
    #: ``Nothing_yet...`` is the game's word for none.
    bonus: DisplayText
    bonus_amount: Numeric

    class Meta:
        match_on = "position"
        title = "name"
        hide = ("position",)

    def render(self) -> str:
        return str(self.name)

