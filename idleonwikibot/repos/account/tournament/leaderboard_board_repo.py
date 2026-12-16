"""Each recorded leaderboard's newest top three, its players, its days and its first place's scores."""

from __future__ import annotations

from collections.abc import Sequence

from idleonwikibot.models.account.tournament.leaderboard_board import (
    LeaderboardBoard,
    LeaderboardDay,
    LeaderboardFirstScore,
    LeaderboardPet,
    LeaderboardPlace,
    LeaderboardPlayer,
    LeaderboardRecord,
    LeaderboardStanding,
)
from idleonwikibot.models.plumbing.server.leaderboard_history import LeaderboardHistory
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.account.pets.companion_repo import CompanionRepo
from idleonwikibot.repos.account.tournament.tournament_division_repo import (
    TournamentDivisionRepo,
)
from idleonwikibot.repos.account.tournament.tournament_raid_day_repo import (
    TournamentRaidDifficultyRepo,
)
from idleonwikibot.repos.plumbing.server.leaderboard_history_repo import (
    LeaderboardHistoryRepo,
)


def by_board_day_place(one: LeaderboardHistory) -> tuple[str, int, int]:
    """By board, then day, then place."""
    return one.board, one.day, one.place


def players(rows: Sequence[LeaderboardHistory], board: LeaderboardBoard) -> list[LeaderboardPlayer]:
    """Each player of ``board`` in ``rows``, the most days placed first, then the best place, then by name."""
    seen: dict[str, list[LeaderboardHistory]] = {}
    for one in rows:
        if one.board == board.board:
            seen.setdefault(one.name, []).append(one)
    found = [LeaderboardPlayer.from_record(
        board, slot=f"{board.board}:{name}", name=name, placed=len({one.day for one in places}),
        best=min(one.place for one in places), firsts=sum(1 for one in places if one.place == 1),
        top_score=max(one.score for one in places)) for name, places in seen.items()]
    return sorted(found, key=most_placed)


def most_placed(one: LeaderboardPlayer) -> tuple[int, int, str]:
    """The most days placed first, then the best place, then by name."""
    return -one.placed, one.best, one.name


def days(rows: Sequence[LeaderboardHistory], board: LeaderboardBoard) -> list[LeaderboardDay]:
    """Each recorded day of ``board`` in ``rows``, newest first, with its first three places."""
    found: list[LeaderboardDay] = []
    for day in sorted({one.day for one in rows if one.board == board.board}, reverse=True):
        places = {one.place: LeaderboardStanding.from_record(one) for one in rows
                  if one.board == board.board and one.day == day}
        found.append(LeaderboardDay.from_record(board, slot=f"{board.board}:{day}", day=day, first=places.get(1),
                                                second=places.get(2), third=places.get(3)))
    return found


class LeaderboardBoardRepo(Repository[LeaderboardBoard]):
    """Each board `LeaderboardHistoryRepo` recorded, by its id: a division's name (`TournamentDivisionRepo`) for
    ``T<n>``, a raid difficulty's label (`TournamentRaidDifficultyRepo`) for ``R<n>``, else its id."""

    place = Place("Tournament")

    history: LeaderboardHistoryRepo
    divisions: TournamentDivisionRepo
    difficulties: TournamentRaidDifficultyRepo

    def build(self) -> None:
        names: dict[str, str] = {}
        for one in self.divisions.as_list:
            names[f"T{one.index}"] = one.name
        for index, raid in enumerate(self.difficulties.as_list):
            names[f"R{index}"] = raid.difficulty
        for board in sorted({one.board for one in self.history.as_list}):
            self.add(board, LeaderboardBoard(board=board, board_name=names.get(board, board)))

    def ordered(self) -> list[LeaderboardHistory]:
        """Every recorded place, by board, then day, then place."""
        return sorted(self.history.as_list, key=by_board_day_place)


class LeaderboardPlaceRepo(Repository[LeaderboardPlace]):
    """Each place of every board's newest recorded day, keyed ``board:place``, its pets named by their
    `CompanionRepo` row."""

    #: Players' names, scores and pets from the server: not game content, so off the changelog.
    place = Place("Tournament", plumbing=True)

    boards: LeaderboardBoardRepo
    companions: CompanionRepo

    def build(self) -> None:
        rows = self.boards.ordered()
        for board in self.boards.as_list:
            held = [one for one in rows if one.board == board.board]
            newest = max(one.day for one in held)
            for one in (one for one in held if one.day == newest):
                self.add(f"{board.board}:{one.place}", LeaderboardPlace.from_record(
                    one, board_name=board.board_name, slot=f"{board.board}:{one.place}", pets=self._pets(one)))

    def _pets(self, one: LeaderboardHistory) -> list[LeaderboardPet]:
        companions = self.companions.as_list
        found: list[LeaderboardPet] = []
        for token in one.pets:
            index = int(token.split(",")[0])
            if index >= len(companions):
                self.version.problem(f"Leaderboards: no companion {index}")
                continue
            found.append(LeaderboardPet(name=companions[index].shown_name))
        return found


class LeaderboardPlayerRepo(Repository[LeaderboardPlayer]):
    """Each player of each board (`players`), keyed ``board:name``."""

    #: Players' names, scores and pets from the server: not game content, so off the changelog.
    place = Place("Tournament", plumbing=True)

    boards: LeaderboardBoardRepo

    def build(self) -> None:
        rows = self.boards.ordered()
        self.add_rows(dict(enumerate(one for board in self.boards.as_list for one in players(rows, board))), key="slot")


class LeaderboardDayRepo(Repository[LeaderboardDay]):
    """Each recorded day of each board (`days`), keyed ``board:day``."""

    place = Place("Tournament", plumbing=True)

    boards: LeaderboardBoardRepo

    def build(self) -> None:
        rows = self.boards.ordered()
        self.add_rows(dict(enumerate(one for board in self.boards.as_list for one in days(rows, board))), key="slot")


class LeaderboardFirstScoreRepo(Repository[LeaderboardFirstScore]):
    """The first place's score on each recorded day of each board, keyed ``board:day``, by board then day."""

    place = Place("Tournament", plumbing=True)

    boards: LeaderboardBoardRepo

    def build(self) -> None:
        for one in self.boards.ordered():
            board = self.boards.get(one.board)
            if one.place == 1 and board is not None:
                self.add(f"{one.board}:{one.day}", LeaderboardFirstScore.from_record(
                    board, slot=f"{one.board}:{one.day}", day=one.day, first_score=one.score))


class LeaderboardRecordRepo(Repository[LeaderboardRecord]):
    """One row, ``record``: how many days `LeaderboardHistoryRepo` recorded any board on."""

    place = Place("Tournament", plumbing=True)

    history: LeaderboardHistoryRepo

    def build(self) -> None:
        self.add("record", LeaderboardRecord(days=len({one.day for one in self.history.as_list})))
