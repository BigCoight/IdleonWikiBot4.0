"""The Bog Log minigame's guesses."""

from __future__ import annotations

from typing import Any

from idleonwikibot.models._core.plain_values import whole_of
from idleonwikibot.models.world_5.sailing.bog_log_guess import BogLogGuess
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.plumbing.game_lists.rando_listo2_repo import RandoListo2Repo

#: The `RandoListo2` entries the minigame reads, by their names in
#: `overrides/tables/randolisto2.toml`.
DEATH_CARDS, HOURS_WON = "bog_log_death_cards", "bog_log_hours_won"


class BogLogGuessRepo(Repository[BogLogGuess]):
    """`RandoListo2[6]` and `[7]`, one row per guess, keyed by the guess.

    The game reads the death cards at ``RandoListo2[6][min(round, 9)]`` and the
    hours at ``RandoListo2[7][min(round, 12)]``, so every round past the later
    clamp repeats it. Both lists are padded with their last value past those
    positions, so the rows run to the last position at which either list
    changes, and no further.
    """

    sections = ()
    place = Place("Sailing")

    rando: RandoListo2Repo

    def build(self) -> None:
        try:
            deaths = self.rando.elements(DEATH_CARDS)
            hours = self.rando.elements(HOURS_WON)
        except KeyError as error:
            self.version.problem(
                f"RandoListo2 has no entry named {error}, so no Bog Log guess can "
                f"be read"
            )
            return
        if not deaths or not hours:
            self.version.problem("RandoListo2's Bog Log guess lists are empty")
            return
        rounds = max(_last_change(deaths), _last_change(hours)) + 1
        for round_ in range(rounds):
            try:
                guess = BogLogGuess(
                    guess=round_ + 1,
                    death_cards=whole_of(deaths[min(round_, len(deaths) - 1)]),
                    hours_won=whole_of(hours[min(round_, len(hours) - 1)]),
                )
            except ValueError as error:
                self.version.problem(f"RandoListo2 Bog Log round {round_}: {error}")
                continue
            self.add(str(guess.guess), guess)


def _last_change(values: list[Any]) -> int:
    """The last position whose value differs from the one before it, or 0."""
    for position in range(len(values) - 1, 0, -1):
        if values[position] != values[position - 1]:
            return position
    return 0
