"""The tournament's raids and seasons: the last reading's and every recorded day's."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from idleonwikibot.core.extract.server_pass import HISTORY_SECTION
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.plumbing.server.tournament_raid_history_repo import (
    TournamentRaidLineupHistoryRepo,
    TournamentRaidLootHistoryRepo,
)
from idleonwikibot.repos.plumbing.server.tournament_raid_repo import (
    TournamentRaidLineupRepo,
    TournamentRaidLootRepo,
    packed,
    runs,
)
from idleonwikibot.repos.plumbing.server.tournament_season_repo import (
    TournamentSeasonRepo,
)
from idleonwikibot.repos.plumbing.server.tournament_shop_item_repo import TOURNAMENT

LOOT = ["170,20", "170,15;172,30", "170,10;172,25;173,50"]
LINEUP = ["170,0;170,0;170,0", "170,0;171,0;171,0", "172,1;173,1;173,1"]


def _version(tmp_path: Path, days: list[dict[str, Any]] | None = None) -> Version:
    sections = tmp_path / "sections" / "1.00"
    sections.mkdir(parents=True)
    companions = [[f"pet{n}", "", "0", "0", "0", "0", "0", "0"] for n in range(174)]
    (sections / "CompanionDB.json").write_text(json.dumps(companions), encoding="utf-8")
    reading = {"taken": "2026-10-14T06:11:46Z", "fields": {"S": 238, "RD": 114, "RR": LOOT, "RL": LINEUP}}
    (sections / f"{TOURNAMENT}.json").write_text(json.dumps(reading), encoding="utf-8")
    (sections / f"{HISTORY_SECTION}.json").write_text(json.dumps({"days": days or []}), encoding="utf-8")
    return Version("1.00", tmp_path / "sections")


def test_a_packed_raid_string_is_its_pairs_and_a_roster_its_runs() -> None:
    assert packed("170,10;172,25") == [(170, 10), (172, 25)]
    assert packed("") == []
    assert runs([(170, 0), (170, 0), (171, 0), (170, 0)]) == [(170, 0, 2), (171, 0, 1), (170, 0, 1)]


def test_the_last_reading_gives_each_difficulty_s_loot_and_roster(tmp_path: Path) -> None:
    version = _version(tmp_path)
    loot = TournamentRaidLootRepo.load(version)
    assert [(one.difficulty, one.companion_id, one.one_in) for one in loot.as_list] == [
        (0, "pet170", 20), (1, "pet170", 15), (1, "pet172", 30),
        (2, "pet170", 10), (2, "pet172", 25), (2, "pet173", 50),
    ]
    assert loot.by_key["2:pet173"].raid_day == 114
    lineup = TournamentRaidLineupRepo.load(version)
    assert [(one.difficulty, one.companion_id, one.plus, one.count) for one in lineup.as_list] == [
        (0, "pet170", False, 3), (1, "pet170", False, 1), (1, "pet171", False, 2),
        (2, "pet172", True, 1), (2, "pet173", True, 2),
    ]


def test_the_history_keeps_only_days_recorded_with_raids(tmp_path: Path) -> None:
    days = [
        {"day": 238, "at": "2026-10-14T06:47:34Z", "shop": [], "lvl": []},
        {"day": 239, "at": "2026-10-15T06:47:34Z", "shop": [], "lvl": [], "rd": 115, "rr": LOOT[:1], "rl": LINEUP[:1]},
    ]
    version = _version(tmp_path, days)
    assert sorted(TournamentRaidLootHistoryRepo.load(version).by_key) == ["239:0:pet170"]
    assert sorted(TournamentRaidLineupHistoryRepo.load(version).by_key) == ["239:0:1"]


def test_a_season_starts_at_the_previous_season_s_end(tmp_path: Path) -> None:
    days = [
        {"day": 238, "at": "2026-10-14T06:47:34Z", "season": "5", "eos": 1792353600, "req": [0, 150]},
        {"day": 239, "at": "2026-10-15T06:47:34Z", "season": "5", "eos": 1792353600, "req": [0, 150]},
        {"day": 244, "at": "2026-10-20T06:47:34Z", "season": "6", "eos": 1795000000, "r": [0, 16, 70]},
    ]
    seasons = TournamentSeasonRepo.load(_version(tmp_path, days))
    five, six = seasons.by_key["5"], seasons.by_key["6"]
    assert (five.start, five.end, five.first_day, five.last_day) == (None, "2026-10-18T20:00:00Z", 238, 239)
    assert six.start == "2026-10-18T20:00:00Z"
    assert six.division_points == [0, 16, 70]


def test_a_raid_is_listed_under_each_season_that_held_its_newest_loot_and_roster(tmp_path: Path) -> None:
    from idleonwikibot.repos.account.tournament.tournament_season_listing_repo import (
        raid_seasons,
    )

    def day(number: int, season: str, loot: list[str]) -> dict[str, Any]:
        return {"day": number, "at": "2026-10-14T06:47:34Z", "season": season, "eos": 1792353600 + int(season),
                "rd": number, "rr": loot, "rl": LINEUP[:1]}

    days = [day(238, "4", ["170,30"]), day(239, "5", ["170,20"]), day(240, "5", ["170,20"]), day(241, "6", ["170,20"])]
    version = _version(tmp_path, days)
    found = raid_seasons(
        TournamentRaidLootHistoryRepo.load(version).as_list,
        TournamentRaidLineupHistoryRepo.load(version).as_list,
        TournamentSeasonRepo.load(version).as_list,
    )
    assert found == {0: [5, 6]}


def test_the_leaderboards_count_each_player_s_days_and_places() -> None:
    from idleonwikibot.core.wiki.words import with_score
    from idleonwikibot.models.account.tournament.leaderboard_board import LeaderboardBoard
    from idleonwikibot.models.plumbing.server.leaderboard_history import (
        LeaderboardHistory,
    )
    from idleonwikibot.repos.account.tournament.leaderboard_board_repo import (
        days,
        players,
    )

    def place(day: int, number: int, name: str, score: float) -> LeaderboardHistory:
        return LeaderboardHistory(board="T0", kind="tournament", index=0, day=day, place=number, name=name,
                                  score=score, taken="2026-10-14T06:00:00Z")

    rows = [place(1, 1, "Ann", 10), place(1, 2, "Bo", 9), place(2, 1, "Bo", 12), place(2, 2, "Ann", 11)]
    board = LeaderboardBoard(board="T0", board_name="Bronze")
    found = {one.name: one for one in players(rows, board)}
    assert (found["Ann"].placed, found["Ann"].best, found["Ann"].firsts, found["Ann"].top_score) == (2, 1, 1, 11)
    assert found["Bo"].firsts == 1
    assert [with_score(one.first) for one in days(rows, board)] == ["Bo (12)", "Ann (10)"]


def test_a_duel_is_won_by_power_over_combined_power() -> None:
    from idleonwikibot.repos.account.tournament.raid_odds import win_chance

    assert win_chance(150, 1, [50]) == 0.75
    assert win_chance(100, 1, [100]) == 0.5
    # Two 50 power pets against one 100 power pet: the first wins 1 in 3, else the second does.
    assert abs(win_chance(100, 2, [100]) - 5 / 9) < 1e-12
    assert win_chance(100, 0, [100]) == 0.0
    assert win_chance(100, 3, []) == 0.0


def test_a_win_is_surer_with_more_power_and_a_longer_roster_is_harder() -> None:
    from idleonwikibot.repos.account.tournament.raid_odds import win_chance

    assert win_chance(4000, 20, [130.0] * 12) < win_chance(8000, 20, [130.0] * 12)
    assert win_chance(4000, 20, [130.0] * 24) < win_chance(4000, 20, [130.0] * 12)
