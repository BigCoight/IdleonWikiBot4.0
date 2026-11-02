"""One bonus Multi Meritocracy can elect."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.bonus_face import GivesItsBonus
from idleonwikibot.models._core.columns import column as at
from idleonwikibot.models._core.term_row import KeyedByIndex, WordsInDescription
from idleonwikibot.models._core.types import Count, DisplayText, Numeric


class MeritocracyBonus(GivesItsBonus, Model, WordsInDescription, KeyedByIndex):
    """One triple of `NinjaInfo[41]`: what the elected bonus gives.

    The `MeritocBonusz` rule returns `bonus` times the meritocracy multiplier
    for the triple the account has elected. The text carries `}` where the game
    writes the resulting multiplier, which is `1 + bonus / 100`. Triple 0,
    "Multiplies everything in the game by 1.00x", is the neutral entry. The
    third value of each triple is `0` throughout and read nowhere; it is not
    modelled, and is asked of the developer.
    """

    index: Count
    description: DisplayText = at(0)
    bonus: Numeric = at(1)

    class Meta:
        width = 3
        match_on = "index"
        hide = ("index",)

    def render(self) -> str:
        return str(self.description)

