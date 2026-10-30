"""LeaderboardHistory."""

from __future__ import annotations

from idleonwikibot.models._core.plain_values import TextsByKey
from idleonwikibot.models.plumbing.server.leaderboard_history import LeaderboardHistory
from idleonwikibot.models.plumbing.server.server_documents import (
    LeaderboardLine,
    LeaderboardPlace,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import Section, Value
from idleonwikibot.repos._core.places import Place

#: The section the server pass writes the recorded lines as.
HISTORY = "_server_leaderboard_history"


def standings(lines: list[LeaderboardLine]) -> list[LeaderboardLine]:
    """Each board's last line of each day, which is its standing; earlier ones are dropped."""
    last: dict[tuple[str, int], LeaderboardLine] = {}
    for line in lines:
        last[(line.board, line.day)] = line
    return list(last.values())


class LeaderboardHistoryRepo(Repository[LeaderboardHistory]):
    """The top three of every recorded board, one row per board per day per place.

    Keyed ``board:day:place``. When a day has several lines for a board, the last
    one is the standing; earlier ones are dropped.
    """

    lines = Section(LeaderboardLine, HISTORY, entry="lines")
    pets = Value(TextsByKey, HISTORY, entry="pets")
    place = Place("Server")

    def build(self) -> None:
        pets = self.pets.values
        for line in standings(list(self.lines.values())):
            kind = "tournament" if line.board.startswith("T") else "raid"
            for place, row in enumerate(line.top, start=1):
                standing = LeaderboardPlace.from_row(row)
                self.add(
                    f"{line.board}:{line.day}:{place}",
                    LeaderboardHistory(
                        board=line.board,
                        kind=kind,
                        index=int(line.board[1:]),
                        day=line.day,
                        place=place,
                        name=standing.name,
                        score=standing.score,
                        pet_power=standing.power,
                        pets=[pets[str(number)] for number in standing.pets],
                        taken=line.at,
                    ),
                )
