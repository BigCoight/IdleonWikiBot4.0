"""``Module:Leaderboards/data.json``: the top three of each tournament division and raid tier.

The server keeps six public boards, the top three of each (``LeaderboardHistoryRepo``);
a player's name is published as the game's public leaderboard shows it, with the pets
the entry lists and nothing else. Every figure is counted from the days recorded: a day
not recorded is left out.
"""

from __future__ import annotations

import functools
from typing import Any

from idleonwikibot.core.wiki import columns as col
from idleonwikibot.core.wiki.schedule import update_values
from idleonwikibot.core.wiki.subject import Subject, Table
from idleonwikibot.models.plumbing.server.leaderboard_history import LeaderboardHistory
from idleonwikibot.overrides.constants import bot_parameter
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.account.pets.companion_repo import CompanionRepo
from idleonwikibot.repos.account.tournament.tournament_division_repo import (
    TournamentDivisionRepo,
)
from idleonwikibot.repos.account.tournament.tournament_raid_names_record_facts import (
    TournamentRaidNamesRecordFacts,
)
from idleonwikibot.repos.plumbing.server.leaderboard_history_repo import (
    LeaderboardHistoryRepo,
)

#: How many recorded days a board waits for before its graph is drawn.
GRAPH_FROM = bot_parameter(7, why="a bound, step or probe of the bot's own search, not a value of the game")

PICTURE = "{name} Idle.gif"


class Leaderboards(Subject):
    """Each board's latest top three, its players' records and its top three by day, filtered by ``board``."""

    place = Place("Tournament")

    latest = Table(
        "latest_rows", key="slot", filters=("board",), caption="{board_name}, Day {day}",
        values="board_values",
        columns=[
            col.amount("Place", "place"),
            col.plain("Player", "name"),
            col.number("Score", "score", commas=True),
            col.number("Pet Power", "pet_power", commas=True, empty=""),
            col.list_of("Pets", "pets", col.picture(file=PICTURE, size=24, id="picture"), sep=" ", role="long"),
        ],
    )
    players = Table(
        "player_rows", key="slot", filters=("board",), caption="{board_name} Players", sortable=True,
        columns=[
            col.plain("Player", "name"),
            col.amount("Days Placed", "placed"),
            col.amount("Best Place", "best"),
            col.amount("Days First", "firsts"),
            col.number("Best Score", "top_score", commas=True),
        ],
    )
    history = Table(
        "history_rows", key="slot", filters=("board",), caption="{board_name} by Day", sortable=True,
        columns=[
            col.amount("Day", "day"),
            col.plain("First", "first"),
            col.plain("Second", "second"),
            col.plain("Third", "third"),
        ],
    )
    scores = Table(
        "score_rows", key="slot", filters=("board",), caption="{board_name} First Place Score",
        values="score_values",
        columns=[
            col.amount("Day", "day"),
            col.number("Score", "first_score", commas=True),
        ],
    )

    updates = Table("_no_rows", key="key", notes=False, values="update_values")

    # -- readings -----------------------------------------------------------

    def _no_rows(self) -> list[dict[str, Any]]:
        return []

    def update_values(self) -> dict[str, Any]:
        """How often the readings are taken and the newest one (:mod:`core.wiki.schedule`)."""
        return update_values(one.taken for one in self._rows)

    @functools.cached_property
    def _rows(self) -> list[LeaderboardHistory]:
        return sorted(self.source.repo(LeaderboardHistoryRepo).as_list, key=lambda one: (one.board, one.day, one.place))

    @functools.cached_property
    def _names(self) -> dict[str, str]:
        found = {f"T{one.index}": one.name for one in self.source.repo(TournamentDivisionRepo).as_list}
        raids = self.source.repo(TournamentRaidNamesRecordFacts).row()
        for index, label in enumerate(raids.labels if raids else []):
            found[f"R{index}"] = label.title()
        return found

    def _board(self, board: str) -> dict[str, Any]:
        return {"board": board, "board_name": self._names.get(board, board)}

    def _pet(self, token: str) -> dict[str, Any] | None:
        index = int(token.split(",")[0])
        companions = self.source.repo(CompanionRepo).as_list
        if index >= len(companions):
            self.source.version.problem(f"Leaderboards: no companion {index}")
            return None
        return {"name": companions[index].display_name}

    def board_values(self) -> dict[str, Any]:
        return {"boards": [self._board(board) for board in self._boards()]}

    def _boards(self) -> list[str]:
        return sorted({one.board for one in self._rows})

    # -- the tables ---------------------------------------------------------

    def latest_rows(self) -> list[dict[str, Any]]:
        rows: list[dict[str, Any]] = []
        for board in self._boards():
            held = [one for one in self._rows if one.board == board]
            newest = max(one.day for one in held)
            for one in held:
                if one.day != newest:
                    continue
                pets = [pet for token in one.pets if (pet := self._pet(token))]
                rows.append({
                    **self._board(board), "slot": f"{board}:{one.place}", "day": one.day,
                    "place": one.place, "name": one.name, "score": one.score,
                    "pet_power": one.pet_power, "pets": pets,
                })
        return rows

    def player_rows(self) -> list[dict[str, Any]]:
        rows: list[dict[str, Any]] = []
        for board in self._boards():
            seen: dict[str, list[LeaderboardHistory]] = {}
            for one in self._rows:
                if one.board == board:
                    seen.setdefault(one.name, []).append(one)
            for name, places in seen.items():
                rows.append({
                    **self._board(board), "slot": f"{board}:{name}", "name": name,
                    "placed": len({one.day for one in places}),
                    "best": min(one.place for one in places),
                    "firsts": sum(1 for one in places if one.place == 1),
                    "top_score": max(one.score for one in places),
                })
        return sorted(rows, key=lambda row: (row["board"], -row["placed"], row["best"], row["name"]))

    def history_rows(self) -> list[dict[str, Any]]:
        rows: list[dict[str, Any]] = []
        for board in self._boards():
            days = sorted({one.day for one in self._rows if one.board == board}, reverse=True)
            for day in days:
                places = {one.place: f"{one.name} ({one.score:,.0f})" for one in self._rows
                          if one.board == board and one.day == day}
                rows.append({**self._board(board), "slot": f"{board}:{day}", "day": day,
                             "first": places.get(1, ""), "second": places.get(2, ""), "third": places.get(3, "")})
        return rows

    def score_rows(self) -> list[dict[str, Any]]:
        return [
            {**self._board(one.board), "slot": f"{one.board}:{one.day}", "day": one.day, "first_score": one.score}
            for one in self._rows if one.place == 1
        ]

    def score_values(self) -> dict[str, Any]:
        return {"graphFrom": GRAPH_FROM}
