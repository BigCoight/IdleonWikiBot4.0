"""The chance of winning each raid difficulty, sampled by total pet power and number of pets."""

from __future__ import annotations

from idleonwikibot.models.account.tournament.tournament_standing import TournamentRaidOdds
from idleonwikibot.models.plumbing.server.tournament_raid_lineup import (
    TournamentRaidLineup,
)
from idleonwikibot.overrides.constants import bot_parameter
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.account.pets.companion_repo import CompanionRepo
from idleonwikibot.repos.account.tournament.raid_odds import win_chance
from idleonwikibot.repos.account.tournament.tournament_raid_day_repo import (
    TournamentRaidDifficultyRepo,
    latest,
)
from idleonwikibot.repos.plumbing.server.tournament_raid_history_repo import (
    TournamentRaidLineupHistoryRepo,
)
from idleonwikibot.repos.plumbing.server.tournament_raid_repo import (
    TournamentRaidLineupRepo,
)

#: The totals of pet power and the numbers of pets the win chances are drawn for.
TOTAL_POWERS = bot_parameter((1000, 2000, 3000, 5000, 7500, 10000, 15000, 20000, 30000, 50000), why="the totals of pet power the win chances are sampled at")
PET_COUNTS = bot_parameter((10, 20, 30, 50, 75, 100, 150), why="the numbers of pets the win chances are sampled at")
#: A win chance below one in a million is left out of the table.
LEAST_SHOWN = bot_parameter(1e-6, why="a bound, step or probe of the bot's own search, not a value of the game")


class TournamentRaidOddsRepo(Repository[TournamentRaidOdds]):
    """Each difficulty's chance of a win (`win_chance`) for each of `TOTAL_POWERS` and `PET_COUNTS`, keyed
    ``difficulty:power``, against its newest roster (`latest` of `TournamentRaidLineupHistoryRepo`, else
    `TournamentRaidLineupRepo`), each pet at its `CompanionRepo` tournament power."""

    place = Place("Tournament", plumbing=True)

    recorded: TournamentRaidLineupHistoryRepo
    reading: TournamentRaidLineupRepo
    companions: CompanionRepo
    difficulties: TournamentRaidDifficultyRepo

    def build(self) -> None:
        for difficulty, raid in sorted(self._powers().items()):
            for power in TOTAL_POWERS:
                chances = [win_chance(power, pets, raid) for pets in PET_COUNTS]
                self.add(f"{difficulty}:{power}", TournamentRaidOdds.from_record(
                    self.difficulties.of(difficulty), power=power,
                    chances=[chance if chance >= LEAST_SHOWN else None for chance in chances]))

    def _powers(self) -> dict[int, list[float]]:
        """Each difficulty's pets' power, one entry a pet, in the order the server sends the roster."""
        powers: dict[int, list[float]] = {}
        for one in sorted(latest(self.recorded.as_list, self.reading.as_list), key=roster_order):
            known = self.companions.get(one.companion_id) if one.companion_id else None
            power = (known.tournament_power_plus if one.plus else known.tournament_power) if known else None
            if power is None:
                self.version.problem(f"Tournament: no power for {one.companion_id or one.companion!r}")
                continue
            powers.setdefault(one.difficulty, []).extend([float(power)] * one.count)
        return powers


def roster_order(one: TournamentRaidLineup) -> tuple[int, int]:
    """By difficulty, then the run's place in the roster."""
    return one.difficulty, one.order
