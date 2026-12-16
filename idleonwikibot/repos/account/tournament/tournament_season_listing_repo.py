"""The tournament's seasons, the seasons each raid held, and the divisions' points."""

from __future__ import annotations

from collections.abc import Sequence

from idleonwikibot.models.account.tournament.tournament_standing import (
    TournamentDivisionStanding,
    TournamentRaidSeasons,
    TournamentSeasonListing,
)
from idleonwikibot.models.plumbing.server.tournament_raid_lineup import (
    TournamentRaidLineup,
)
from idleonwikibot.models.plumbing.server.tournament_raid_loot import TournamentRaidLoot
from idleonwikibot.models.plumbing.server.tournament_season import TournamentSeason
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.account.tournament.tournament_division_repo import (
    TournamentDivisionRepo,
)
from idleonwikibot.repos.account.tournament.tournament_raid_day_repo import (
    TournamentRaidDifficultyRepo,
)
from idleonwikibot.repos.plumbing.server.server_var_repo import ServerVarRepo
from idleonwikibot.repos.plumbing.server.tournament_division_points_repo import (
    TournamentDivisionPointsRepo,
)
from idleonwikibot.repos.plumbing.server.tournament_raid_history_repo import (
    TournamentRaidLineupHistoryRepo,
    TournamentRaidLootHistoryRepo,
)
from idleonwikibot.repos.plumbing.server.tournament_season_repo import (
    TournamentSeasonRepo,
    utc,
)

#: The server variables holding the running season's number and its end (seconds since 1970).
SEASON, END = "tgt_season", "tgt_EoS"


class TournamentSeasonListingRepo(Repository[TournamentSeasonListing]):
    """Every season of `TournamentSeasonRepo`, and the running one (`ServerVarRepo`'s ``tgt_season`` and
    ``tgt_EoS``) where no day recorded it, starting at the season before's end; keyed by number, oldest first."""

    place = Place("Tournament")

    seasons: TournamentSeasonRepo
    server: ServerVarRepo

    def build(self) -> None:
        rows = [TournamentSeasonListing.from_record(one) for one in self.seasons.as_list]
        number, end = self.server.get(SEASON), self.server.get(END)
        season = number.number() if number is not None else None
        ends = end.number() if end is not None else None
        if season is not None and ends is not None and self.seasons.get(str(int(season))) is None:
            before = self.seasons.get(str(int(season) - 1))
            rows.append(TournamentSeasonListing(season=int(season), start=before.end if before else None, end=utc(ends)))
        for one in sorted(rows, key=season_number):
            self.add(str(one.season), one)


class TournamentRaidSeasonsRepo(Repository[TournamentRaidSeasons]):
    """Each difficulty of `TournamentRaidDifficultyRepo`, keyed by its place, and the seasons (`raid_seasons`)
    whose recorded days held its newest loot and roster."""

    place = Place("Tournament", plumbing=True)

    difficulties: TournamentRaidDifficultyRepo
    loot: TournamentRaidLootHistoryRepo
    lineup: TournamentRaidLineupHistoryRepo
    seasons: TournamentSeasonRepo

    def build(self) -> None:
        found = raid_seasons(self.loot.as_list, self.lineup.as_list, self.seasons.as_list)
        for index, raid in enumerate(self.difficulties.as_list):
            self.add(str(index), TournamentRaidSeasons.from_record(raid, seasons=found.get(index, [])))


class TournamentDivisionStandingRepo(Repository[TournamentDivisionStanding]):
    """Each division of `TournamentDivisionRepo` that is open, keyed by name, with the points the newest season of
    `TournamentSeasonRepo` that recorded any needs, else the build's last reading (`TournamentDivisionPointsRepo`,
    in the newest season of `TournamentSeasonListingRepo`)."""

    place = Place("Tournament")

    divisions: TournamentDivisionRepo
    seasons: TournamentSeasonRepo
    reading: TournamentDivisionPointsRepo
    listing: TournamentSeasonListingRepo

    def build(self) -> None:
        recorded = [one for one in self.seasons.as_list if one.division_points]
        listed = self.listing.as_list
        points = recorded[-1].division_points if recorded else [one.points for one in self.reading.as_list]
        season = recorded[-1].season if recorded else listed[-1].season if listed else None
        for one in self.divisions.as_list:
            if one.index < len(points) and points[one.index] >= 0:
                self.add(one.name, TournamentDivisionStanding(name=one.name, points=points[one.index], season=season))


def season_number(one: TournamentSeasonListing) -> int:
    """Oldest season first."""
    return one.season


def raid_seasons(
    loot: Sequence[TournamentRaidLoot],
    lineup: Sequence[TournamentRaidLineup],
    seasons: Sequence[TournamentSeason],
) -> dict[int, list[int]]:
    """For each difficulty, the seasons with a recorded day whose loot and roster equal the newest day's."""
    sets: dict[int, dict[int, tuple[list[tuple[str, int]], list[tuple[str, int, bool]]]]] = {}
    for one in loot:
        day = sets.setdefault(one.difficulty, {}).setdefault(one.shop_day or 0, ([], []))
        day[0].append((one.companion_id or str(one.companion), one.one_in))
    for entry in lineup:
        day = sets.setdefault(entry.difficulty, {}).setdefault(entry.shop_day or 0, ([], []))
        day[1].append((entry.companion_id or str(entry.companion), entry.count, entry.plus))
    found: dict[int, list[int]] = {}
    for difficulty, days in sets.items():
        newest = days[max(days)]
        same = {season.season for day, held in days.items() if held == newest
                for season in seasons if season.first_day <= day <= season.last_day}
        found[difficulty] = sorted(same)
    return found
