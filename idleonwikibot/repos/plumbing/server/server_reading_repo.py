"""The newest reading of each recorded server history."""

from __future__ import annotations

from collections.abc import Iterable

from idleonwikibot.models.plumbing.server.server_reading import ServerReading
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.plumbing.server.leaderboard_history_repo import (
    LeaderboardHistoryRepo,
)
from idleonwikibot.repos.plumbing.server.tournament_shop_history_repo import (
    TournamentShopHistoryRepo,
)


def newest(taken: Iterable[str]) -> ServerReading:
    """The latest of ``taken`` (ISO 8601 UTC moments, which order as text)."""
    return ServerReading(last_reading_at=max(taken, default=None))


class TournamentReadingRepo(Repository[ServerReading]):
    """One row, ``reading``: the newest day `TournamentShopHistoryRepo` recorded was read."""

    place = Place("Server")

    shop: TournamentShopHistoryRepo

    def build(self) -> None:
        self.add("reading", newest(one.taken for one in self.shop.as_list))


class LeaderboardReadingRepo(Repository[ServerReading]):
    """One row, ``reading``: the newest board `LeaderboardHistoryRepo` recorded was read."""

    place = Place("Server")

    boards: LeaderboardHistoryRepo

    def build(self) -> None:
        self.add("reading", newest(one.taken for one in self.boards.as_list))
