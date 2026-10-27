"""One round of Summoning's endless mode."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, DisplayText, Numeric


class SummoningEndlessRound(Model):
    """What winning an endless round adds, and the rule the opponent plays by.

    Entries 9 to 12 of the ragged ``SummonEnemies`` list. The game reads the
    first three at ``round mod 40``: entry 9, less one, is the win bonus the
    round adds to (a `SummoningWinBonusRepo` row), entry 10 how much, and entry
    11 the modifier, whose name and description entry 12 holds.
    """

    #: The round, from 0; the game repeats the forty.
    index: Count
    #: The `SummoningWinBonusRepo` row the win adds to.
    win_bonus: Count
    #: What the win adds to it.
    amount: Numeric
    #: The modifier's name, from `SummonEnemies[12]`.
    modifier: DisplayText
    #: What the modifier does.
    modifier_description: DisplayText

    class Meta:
        match_on = "index"
        hide = ("index",)

    def render(self) -> str:
        return f"Endless round {self.index}: {self.modifier}"
