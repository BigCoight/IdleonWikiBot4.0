"""LeaderboardHistory."""

from __future__ import annotations

from typing import Any

from idleonwikibot.models.plumbing.server.leaderboard_history import LeaderboardHistory
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place

#: The section the server pass writes the recorded lines as.
HISTORY = "_server_leaderboard_history"


class LeaderboardHistoryRepo(Repository[LeaderboardHistory]):
    """The top three of every recorded board, one row per board per day per place.

    Keyed ``board:day:place``. When a day has several lines for a board, the last
    one is the standing; earlier ones are dropped.
    """

    sections = (HISTORY,)
    place = Place("Server")

    def build(self) -> None:
        pets = self.section(HISTORY)["pets"]
        last: dict[tuple[str, int], dict[str, Any]] = {}
        for line in self.section(HISTORY)["lines"]:
            last[(line["board"], line["day"])] = line
        for (board, day), line in last.items():
            kind = "tournament" if board.startswith("T") else "raid"
            for place, (name, score, numbers, *power) in enumerate(line["top"], start=1):
                held = [pets[str(number)] for number in numbers]
                self.add(
                    f"{board}:{day}:{place}",
                    LeaderboardHistory(
                        board=board,
                        kind=kind,
                        index=int(board[1:]),
                        day=day,
                        place=place,
                        name=name,
                        score=score,
                        pet_power=power[0] if power else None,
                        pets=held,
                        taken=str(line["at"]),
                    ),
                )
