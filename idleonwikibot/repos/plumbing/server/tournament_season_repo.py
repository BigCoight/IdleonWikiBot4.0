"""TournamentSeason."""

from __future__ import annotations

from datetime import UTC, datetime
from typing import Any

from idleonwikibot.models.plumbing.server.tournament_season import TournamentSeason
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.plumbing.server.tournament_shop_history_repo import HISTORY


def utc(seconds: float) -> str:
    """Seconds since 1970 as an ISO 8601 UTC moment."""
    return datetime.fromtimestamp(seconds, UTC).strftime("%Y-%m-%dT%H:%M:%SZ")


class TournamentSeasonRepo(Repository[TournamentSeason]):
    """Every tournament season the history recorded, keyed by its number.

    A season's end is its last recorded ``tgt_EoS``, which the server may move;
    its start is the previous season's end, where that season was recorded.
    """

    sections = (HISTORY,)
    place = Place("Server")

    def build(self) -> None:
        seen: dict[int, dict[str, Any]] = {}
        for line in self.section(HISTORY)["days"]:
            if line.get("season") is None or line.get("eos") is None:
                continue
            number = int(line["season"])
            held = seen.setdefault(number, {"first_day": line["day"]})
            held |= {"last_day": line["day"], "eos": float(line["eos"]), "points": line.get("r") or []}
        for number in sorted(seen):
            held = seen[number]
            before = seen.get(number - 1)
            self.add(
                str(number),
                TournamentSeason(
                    season=number,
                    end=utc(held["eos"]),
                    start=utc(before["eos"]) if before else None,
                    first_day=held["first_day"],
                    last_day=held["last_day"],
                    division_points=[int(one) for one in held["points"]],
                ),
            )
