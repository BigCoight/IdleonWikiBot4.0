"""One guess of the Bog Log minigame."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count


class BogLogGuess(Model):
    """What one guess of the Bog Log risks and wins.

    From `RandoListo2[6]` and `[7]` at the same round. Each guess draws among
    cards of which ``death_cards`` end the game; a safe guess wins
    ``hours_won`` hours.
    """

    #: The guess, from 1. The game's round counter is ``guess - 1``.
    guess: Count
    #: `RandoListo2[6]`: how many of the cards end the game.
    death_cards: Count
    #: `RandoListo2[7]`: the hours a safe guess wins.
    hours_won: Count

    class Meta:
        match_on = "guess"

    def render(self) -> str:
        return f"Guess {self.guess}"
