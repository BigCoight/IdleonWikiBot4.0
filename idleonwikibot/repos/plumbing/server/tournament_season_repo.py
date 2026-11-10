"""TournamentSeason."""

from __future__ import annotations

from datetime import UTC, datetime

from idleonwikibot.models.plumbing.server.server_documents import TournamentDay
from idleonwikibot.models.plumbing.server.tournament_season import TournamentSeason
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.section import Section
from idleonwikibot.repos.plumbing.server.tournament_shop_history_repo import HISTORY


def utc(seconds: float) -> str:
    """Seconds since 1970 as an ISO 8601 UTC moment."""
    return datetime.fromtimestamp(seconds, UTC).strftime("%Y-%m-%dT%H:%M:%SZ")


def by_season(days: list[TournamentDay]) -> dict[int, list[tuple[float, TournamentDay]]]:
    """Each season's recorded days with its end as each day read it; a day without a season or an end
    is left out."""
    seen: dict[int, list[tuple[float, TournamentDay]]] = {}
    for day in days:
        if day.season is not None and day.eos is not None:
            seen.setdefault(int(day.season), []).append((day.eos, day))
    return seen


class TournamentSeasonRepo(Repository[TournamentSeason]):
    """Every tournament season the history recorded, keyed by its number.

    A season's end is its last recorded ``tgt_EoS``, which the server may move;
    its start is the previous season's end, where that season was recorded.
    """

    days = Section(TournamentDay, HISTORY, entry="days")
    place = Place("Server")

    def build(self) -> None:
        seen = by_season(list(self.days.values()))
        for number in sorted(seen):
            end, last = seen[number][-1]
            before = seen.get(number - 1)
            self.add(
                str(number),
                TournamentSeason(
                    season=number,
                    end=utc(end),
                    start=utc(before[-1][0]) if before else None,
                    first_day=seen[number][0][1].shop_day,
                    last_day=last.shop_day,
                    division_points=last.r,
                ),
            )
