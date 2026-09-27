"""The second positional list-of-lists, ``RandoListo2``.

Fifteen unlabelled arrays with the same problem and the same guard as
``RANDOlist``: the names live outside the game, in
``overrides/tables/randolisto2.toml``, and each carries a sample of the contents
it was assigned to so a row that moves is reported rather than mislabelled.

**Exactly one entry is read by a named rule** -- row 8, by ``BonusAmountcook``
-- so for the other fourteen a reader's name is not available the way it usually
is for ``RANDOlist``. What names an entry here is its own contents, which are
unusually explicit: whole sentences describing what a thing does, and two
families of equal-width rows that line up name against description.

Entries 6 and 7 are the Bog Log minigame's guesses, read into rows by
:meth:`RandoListo2Repo.bog_log_guesses`.
"""

from __future__ import annotations

import typing
from typing import Any

from idleonwikibot.models.world5.bog_log_guess import BogLogGuess
from idleonwikibot.repos.misc.rando_list_repo import RandoListRepo

#: The entries holding the Bog Log's death cards and hours won, per round.
BOG_LOG_DEATH_CARDS, BOG_LOG_HOURS_WON = 6, 7


class RandoListo2Repo(RandoListRepo):
    """Named access to ``RandoListo2``, and the Bog Log guesses as rows.

    Everything else it does is :class:`RandoListRepo`'s; only the section it
    reads and the file naming that section differ.
    """

    sections = ("RandoListo2",)
    category = "Misc"
    names_override: typing.ClassVar[str] = "randolisto2"

    def build(self) -> None:
        super().build()
        self._bog_log_guesses = self._read_bog_log(self.section())

    def bog_log_guesses(self) -> list[BogLogGuess]:
        """The Bog Log's guesses, one row per round that differs from the last.

        The game reads the death cards at ``RandoListo2[6][min(round, 9)]`` and
        the hours at ``RandoListo2[7][min(round, 12)]``, so every round past
        the later clamp repeats it. Both lists are padded with their last value
        past those positions, so the rows run to the last position at which
        either list changes, and no further.
        """
        return list(self._bog_log_guesses)

    def _read_bog_log(self, rows: list[list[Any]]) -> list[BogLogGuess]:
        if len(rows) <= BOG_LOG_HOURS_WON:
            self.version.problem(
                f"RandoListo2 has {len(rows)} entries; the Bog Log guesses were at "
                f"{BOG_LOG_DEATH_CARDS} and {BOG_LOG_HOURS_WON}."
            )
            return []
        deaths = rows[BOG_LOG_DEATH_CARDS]
        hours = rows[BOG_LOG_HOURS_WON]
        if not deaths or not hours:
            self.version.problem("RandoListo2's Bog Log guess lists are empty")
            return []
        rounds = max(_last_change(deaths), _last_change(hours)) + 1
        guesses: list[BogLogGuess] = []
        for round_ in range(rounds):
            try:
                guesses.append(
                    BogLogGuess(
                        guess=round_ + 1,
                        death_cards=deaths[min(round_, len(deaths) - 1)],
                        hours_won=hours[min(round_, len(hours) - 1)],
                    )
                )
            except ValueError as error:
                self.version.problem(f"RandoListo2 Bog Log round {round_}: {error}")
        return guesses


def _last_change(values: list[Any]) -> int:
    """The last position whose value differs from the one before it, or 0."""
    for position in range(len(values) - 1, 0, -1):
        if values[position] != values[position - 1]:
            return position
    return 0
