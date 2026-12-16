"""``Module:Leaderboards/data.json``: the top three of each tournament division and raid tier.

The server keeps six public boards, the top three of each (``LeaderboardHistoryRepo``);
a player's name is published as the game's public leaderboard shows it, with the pets
the entry lists and nothing else. Every figure is counted from the days recorded: a day
not recorded is left out.
"""

from __future__ import annotations

from idleonwikibot.core.wiki import columns as col
from idleonwikibot.core.wiki import declare as d
from idleonwikibot.core.wiki.schedule import ReadingShown
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.words import with_score
from idleonwikibot.overrides.constants import bot_parameter
from idleonwikibot.repos.account.tournament import index as tournament
from idleonwikibot.repos.plumbing.server import index as server

#: How many recorded days a board waits for before its graph is drawn.
GRAPH_FROM = bot_parameter(7, why="a bound, step or probe of the bot's own search, not a value of the game")

PICTURE = "{name} Idle.gif"


class DayShown(d.Shown[tournament.LeaderboardDay]):
    """A day's first three places, each a player and their score."""

    first: str
    second: str
    third: str

    @classmethod
    def of(cls, one: tournament.LeaderboardDay, source: Source, **given: object) -> DayShown:
        return super().of(one, source, first=with_score(one.first), second=with_score(one.second),
                          third=with_score(one.third))


class GraphShown(d.Shown[tournament.LeaderboardRecord]):
    """How many recorded days a board's graph waits for."""

    graph_from: int

    @classmethod
    def of(cls, one: tournament.LeaderboardRecord, source: Source, **given: object) -> GraphShown:
        return super().of(one, source, graph_from=GRAPH_FROM)


class Leaderboards(d.Subject):
    """Each board's latest top three, its players' records and its top three by day, filtered by ``board``."""

    place = d.Place("Tournament")

    latest = d.Table(
        tournament.LeaderboardPlaceRepo, key="slot", filters=("board",), caption="{board_name}, Day {day}",
        columns=[
            col.amount("Place", "place"),
            col.plain("Player", "name"),
            col.number("Score", "score", commas=True),
            col.number("Pet Power", "pet_power", commas=True, empty=""),
            col.list_of("Pets", "pets", col.picture(file=PICTURE, size=24, id="picture"), sep=" ", role="long"),
        ],
    )
    boards = d.Values(tournament.LeaderboardBoardRepo, table="latest", under="boards", names={"board_name": "board_name"})
    players = d.Table(
        tournament.LeaderboardPlayerRepo, key="slot", filters=("board",), caption="{board_name} Players",
        sortable=True,
        columns=[
            col.plain("Player", "name"),
            col.amount("Days Placed", "placed"),
            col.amount("Best Place", "best"),
            col.amount("Days First", "firsts"),
            col.number("Best Score", "top_score", commas=True),
        ],
    )
    history = d.Table(
        tournament.LeaderboardDayRepo, key="slot", row=DayShown, filters=("board",), caption="{board_name} by Day",
        sortable=True,
        columns=[
            col.amount("Day", "day"),
            col.plain("First", "first"),
            col.plain("Second", "second"),
            col.plain("Third", "third"),
        ],
    )
    scores = d.Table(
        tournament.LeaderboardFirstScoreRepo, key="slot", filters=("board",),
        caption="{board_name} First Place Score",
        columns=[
            col.amount("Day", "day"),
            col.number("Score", "first_score", commas=True),
        ],
    )
    graph = d.Values(tournament.LeaderboardRecordRepo, table="scores", one=True, under="", row=GraphShown,
                     hidden=("days",))

    updates = d.Values(server.LeaderboardReadingRepo, table="updates", one=True, row=ReadingShown)
