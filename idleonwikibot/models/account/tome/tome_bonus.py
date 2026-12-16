"""One of the Tome's own bonuses."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.term_row import KeyedByIndex, WordsInBonus
from idleonwikibot.models._core.types import Count, DisplayText


class TomeBonus(Model, WordsInBonus, KeyedByIndex):
    """One label of `NinjaInfo[33]`: a bonus the Tome's score pays.

    The screen draws label *i* beside the value of the `TomeBonus` rule for
    *i*. **The value is a formula of the score and is not here**; only the
    label, with `{` where the game writes the number. The Golden and Singed
    Tome rows reuse labels 0 and 2.
    """

    index: Count
    bonus: DisplayText

    class Meta:
        match_on = "index"
        hide = ("index",)

    def render(self) -> str:
        return str(self.bonus)
