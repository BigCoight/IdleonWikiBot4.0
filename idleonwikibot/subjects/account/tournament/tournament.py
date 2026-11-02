"""``Module:Tournament/data.json``: the tournament's seasons, divisions and raids.

**The server runs the tournament.** It sends a season's number and end
(``tgt_season``, ``tgt_EoS``), the points each open division needs, and each
raid difficulty's roster and loot; the game's files hold only the names
(``TournyStuff``, ``tournament_raid_names``). Every row here is a reading:
the recorded days (``TournamentSeasonRepo``, the raid ``History``
repositories), or the build's last reading where no recorded day holds it.

A season starts at the previous season's end; one whose predecessor was
never recorded shows no start.
"""

from __future__ import annotations

import functools
from collections.abc import Sequence
from typing import Any

from idleonwikibot.core.wiki import columns as col
from idleonwikibot.core.wiki.pacific import LABEL, pacific_date, pacific_minute
from idleonwikibot.core.wiki.schedule import readings_of
from idleonwikibot.core.wiki.subject import Subject, Table
from idleonwikibot.models.plumbing.server.tournament_raid_lineup import (
    TournamentRaidLineup,
)
from idleonwikibot.models.plumbing.server.tournament_raid_loot import TournamentRaidLoot
from idleonwikibot.models.plumbing.server.tournament_season import TournamentSeason
from idleonwikibot.overrides.constants import bot_parameter
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.account.pets.companion_repo import CompanionRepo
from idleonwikibot.repos.account.tournament.tournament_division_repo import (
    TournamentDivisionRepo,
)
from idleonwikibot.repos.account.tournament.tournament_raid_names_record_facts import (
    TournamentRaidNamesRecordFacts,
)
from idleonwikibot.repos.plumbing.server.server_var_repo import ServerVarRepo
from idleonwikibot.repos.plumbing.server.tournament_division_points_repo import (
    TournamentDivisionPointsRepo,
)
from idleonwikibot.repos.plumbing.server.tournament_raid_history_repo import (
    TournamentRaidLineupHistoryRepo,
    TournamentRaidLootHistoryRepo,
)
from idleonwikibot.repos.plumbing.server.tournament_raid_repo import (
    TournamentRaidLineupRepo,
    TournamentRaidLootRepo,
)
from idleonwikibot.repos.plumbing.server.tournament_season_repo import (
    TournamentSeasonRepo,
    utc,
)
from idleonwikibot.repos.plumbing.server.tournament_shop_history_repo import (
    TournamentShopHistoryRepo,
)
from idleonwikibot.subjects.account.tournament.raid_odds import win_chance

PICTURE = "{name} Idle.gif"
#: The totals of pet power and the numbers of pets the win chances are drawn for.
TOTAL_POWERS = bot_parameter((1000, 2000, 3000, 5000, 7500, 10000, 15000, 20000, 30000, 50000), why="the totals of pet power the win chances are sampled at")
PET_COUNTS = bot_parameter((10, 20, 30, 50, 75, 100, 150), why="the numbers of pets the win chances are sampled at")
#: A win chance below one in a million is left out of the table.
LEAST_SHOWN = bot_parameter(1e-6, why="a bound, step or probe of the bot's own search, not a value of the game")
#: The season columns only the wiki's notes fill: the game names no winner.
_UNNAMED = {"major_winner": None, "gold_winner": None, "raid_first": None}


class Tournament(Subject):
    """The tournament's seasons and divisions, and each raid difficulty's loot, roster and changes."""

    place = Place("Tournament")

    seasons = Table(
        "season_rows", key="season", caption="Seasons", form="table",
        columns=[
            col.amount("Season", "season"),
            col.plain(f"Start ({LABEL})", "start", empty="Not recorded"),
            col.plain(f"End ({LABEL})", "end"),
            col.plain("Major Championship Winner", "major_winner", empty=""),
            col.plain("Gold Division Winner", "gold_winner", empty=""),
            col.plain("Raid First Places", "raid_first", empty=""),
        ],
    )
    raid_seasons = Table(
        "raid_season_rows", key="raid", caption="Raids by Season", form="table",
        columns=[
            col.plain("Raid", "raid"),
            col.plain("Difficulty", "difficulty"),
            col.plain("Seasons", "seasons", empty="Not recorded"),
        ],
    )
    divisions = Table(
        "division_rows", key="name", caption="Divisions, Season {season}", form="table",
        columns=[
            col.plain("Division", "name"),
            col.number("Points Needed", "points", commas=True),
        ],
    )
    loot = Table(
        "loot_rows", key="name", filters=("difficulty",), caption="{raid} Loot", form="table",
        values="raid_values",
        columns=[
            col.picture("Pet", file=PICTURE, size=48, name="name", id="picture"),
            col.chance("Chance per Win", "chance"),
        ],
    )
    roster = Table(
        "roster_rows", key="entry", filters=("difficulty",), caption="{raid} Roster", form="table",
        columns=[
            col.picture("Pet", file=PICTURE, size=40, name="entry", id="picture"),
            col.amount("Count", "count"),
        ],
    )
    odds = Table(
        "odds_rows", key="power", filters=("difficulty",), caption="{raid} Win Chance", form="table",
        columns=[
            col.amount("Total Pet Power", "power"),
            col.spread("chances", heads=list(PET_COUNTS), head=lambda pets: f"{pets} Pets", each=col.chance(),
                       empty="&mdash;"),
        ],
    )
    changes = Table(
        "change_rows", key="date", filters=("difficulty",), caption="{difficulty} Loot Changes", form="table",
        skip_empty=True,
        columns=[
            col.plain("From", "date"),
            col.list_of("Loot", "loot", col.plain(field="name", then=[col.chance(field="chance", before=": ")])),
        ],
    )

    updates = Table("_no_rows", key="key", notes=False, values="update_values")

    # -- readings -----------------------------------------------------------

    def _no_rows(self) -> list[dict[str, Any]]:
        return []

    update_values = readings_of(TournamentShopHistoryRepo)

    def _name(self, companion_id: str | None, index: int) -> str:
        known = self.source.repo(CompanionRepo).get(companion_id) if companion_id else None
        if known is None:
            self.source.version.problem(f"Tournament: no companion {companion_id or index!r}")
            return str(companion_id or index)
        return str(known.display_name or companion_id)

    @functools.cached_property
    def _raids(self) -> list[dict[str, Any]]:
        """Each difficulty's label and raid name, easiest first."""
        names = self.source.repo(TournamentRaidNamesRecordFacts).row()
        if names is None:
            return []
        return [
            {"difficulty": label.title(), "raid": raid}
            for label, raid in zip(names.labels, names.names, strict=False)
        ]

    def _latest[M: TournamentRaidLoot | TournamentRaidLineup](
        self, recorded: Sequence[M], last: Sequence[M]
    ) -> list[M]:
        """The newest recorded day's rows, or the build's last reading where no day was recorded with them."""
        if not recorded:
            return list(last)
        newest = max(one.shop_day or 0 for one in recorded)
        return [one for one in recorded if one.shop_day == newest]

    def _difficulty(self, index: int) -> dict[str, Any]:
        raids = self._raids
        return raids[index] if index < len(raids) else {"difficulty": str(index), "raid": str(index)}

    # -- the tables ---------------------------------------------------------

    def season_rows(self) -> list[dict[str, Any]]:
        rows = {
            one.season: {"season": one.season, "start": _shown(one.start), "end": _shown(one.end), **_UNNAMED}
            for one in self.source.repo(TournamentSeasonRepo).as_list
        }
        variables = self.source.repo(ServerVarRepo)
        number, end = variables.get("tgt_season"), variables.get("tgt_EoS")
        if number is not None and end is not None and int(str(number.value)) not in rows:
            season = int(str(number.value))
            before = rows.get(season - 1)
            rows[season] = {"season": season, "start": before["end"] if before else None,
                            "end": _shown(utc(float(str(end.value)))), **_UNNAMED}
        return [rows[one] for one in sorted(rows)]

    def raid_season_rows(self) -> list[dict[str, Any]]:
        """Each difficulty, and the seasons whose recorded days held its latest loot and roster."""
        found = raid_seasons(
            self.source.repo(TournamentRaidLootHistoryRepo).as_list,
            self.source.repo(TournamentRaidLineupHistoryRepo).as_list,
            self.source.repo(TournamentSeasonRepo).as_list,
        )
        return [
            {**raid, "seasons": ", ".join(str(one) for one in found.get(index, [])) or None}
            for index, raid in enumerate(self._raids)
        ]

    def division_rows(self) -> list[dict[str, Any]]:
        seasons = self.source.repo(TournamentSeasonRepo).as_list
        recorded = [one for one in seasons if one.division_points]
        points = (recorded[-1].division_points if recorded
                  else [one.points for one in self.source.repo(TournamentDivisionPointsRepo).as_list])
        season = recorded[-1].season if recorded else self.season_rows()[-1]["season"] if self.season_rows() else None
        names = self.source.repo(TournamentDivisionRepo).as_list
        return [
            {"name": one.name, "points": points[one.index], "season": season}
            for one in names
            if one.index < len(points) and points[one.index] >= 0
        ]

    def loot_rows(self) -> list[dict[str, Any]]:
        latest = self._latest(self.source.repo(TournamentRaidLootHistoryRepo).as_list,
                              self.source.repo(TournamentRaidLootRepo).as_list)
        return [
            {**self._difficulty(one.difficulty), "name": self._name(one.companion_id, one.companion),
             "chance": 1 / one.one_in, "date": pacific_date(one.taken)}
            for one in latest
        ]

    def raid_values(self) -> dict[str, Any]:
        latest = self.loot_rows()
        return {"raids": self._raids, "date": latest[0]["date"] if latest else None}

    def roster_rows(self) -> list[dict[str, Any]]:
        latest = self._latest(self.source.repo(TournamentRaidLineupHistoryRepo).as_list,
                              self.source.repo(TournamentRaidLineupRepo).as_list)
        counted: dict[tuple[int, str], dict[str, Any]] = {}
        for one in latest:
            name = self._name(one.companion_id, one.companion)
            entry = f"{name}+" if one.plus else name
            row = counted.setdefault((one.difficulty, entry), {
                **self._difficulty(one.difficulty), "entry": entry, "name": name, "count": 0})
            row["count"] += one.count
        return list(counted.values())

    def _raid_powers(self) -> dict[int, list[float]]:
        """Each difficulty's pets' power, one entry a pet, in the order the server sends the roster."""
        companions = self.source.repo(CompanionRepo)
        latest = self._latest(self.source.repo(TournamentRaidLineupHistoryRepo).as_list,
                              self.source.repo(TournamentRaidLineupRepo).as_list)
        powers: dict[int, list[float]] = {}
        for one in sorted(latest, key=lambda row: (row.difficulty, row.order)):
            known = companions.get(one.companion_id) if one.companion_id else None
            power = (known.tournament_power_plus if one.plus else known.tournament_power) if known else None
            if power is None:
                self.source.version.problem(f"Tournament: no power for {one.companion_id or one.companion!r}")
                continue
            powers.setdefault(one.difficulty, []).extend([float(power)] * one.count)
        return powers

    def odds_rows(self) -> list[dict[str, Any]]:
        """The chance of winning each raid for each total of pet power and number of pets."""
        rows: list[dict[str, Any]] = []
        for difficulty, raid in sorted(self._raid_powers().items()):
            for power in TOTAL_POWERS:
                rows.append({
                    **self._difficulty(difficulty),
                    "power": power,
                    "chances": [
                        chance if chance >= LEAST_SHOWN else None
                        for chance in (win_chance(power, pets, raid) for pets in PET_COUNTS)
                    ],
                })
        return rows

    def change_rows(self) -> list[dict[str, Any]]:
        """Each recorded day a difficulty's loot differed from the day recorded before it."""
        by_day: dict[tuple[int, int], list[TournamentRaidLoot]] = {}
        for one in self.source.repo(TournamentRaidLootHistoryRepo).as_list:
            by_day.setdefault((one.difficulty, one.shop_day or 0), []).append(one)
        rows: list[dict[str, Any]] = []
        before: dict[int, list[tuple[str, int]]] = {}
        for (difficulty, _day), entries in sorted(by_day.items()):
            loot = [(self._name(one.companion_id, one.companion), one.one_in) for one in entries]
            if before.get(difficulty) != loot:
                rows.append({
                    **self._difficulty(difficulty),
                    "date": pacific_date(entries[0].taken),
                    "loot": [{"name": name, "chance": 1 / one_in} for name, one_in in loot],
                })
            before[difficulty] = loot
        return rows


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


def _shown(moment: str | None) -> str | None:
    """An ISO 8601 UTC moment as the page shows it, in Pacific time: ``2026-10-18 13:00``."""
    return pacific_minute(moment) if moment else None
