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

from idleonwikibot.core.wiki import columns as col
from idleonwikibot.core.wiki import declare as d
from idleonwikibot.core.wiki.pacific import headed, pacific_minute_or_none
from idleonwikibot.core.wiki.schedule import ReadingShown
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.words import counted, with_commas
from idleonwikibot.repos.account.tournament import index as tournament
from idleonwikibot.repos.account.tournament.tournament_raid_odds_repo import PET_COUNTS
from idleonwikibot.repos.plumbing.server import index as server

PICTURE = "{name} Idle.gif"
#: The win chance columns' headings, one a number of pets.
PET_HEADS: list[str | None] = [counted(pets, "Pet") for pets in PET_COUNTS]


class SeasonShown(d.Shown[tournament.TournamentSeasonListing]):
    """A season's start and end in Pacific time, to the minute, and the winners only the wiki's notes name."""

    start: str | None
    end: str | None
    major_winner: str | None = None
    gold_winner: str | None = None
    raid_first: str | None = None

    @classmethod
    def of(cls, one: tournament.TournamentSeasonListing, source: Source, **given: object) -> SeasonShown:
        return super().of(one, source, start=pacific_minute_or_none(one.start), end=pacific_minute_or_none(one.end))


class RaidSeasonsShown(d.Shown[tournament.TournamentRaidSeasons]):
    """A raid's seasons as a list the page writes."""

    seasons: str | None

    @classmethod
    def of(cls, one: tournament.TournamentRaidSeasons, source: Source, **given: object) -> RaidSeasonsShown:
        return super().of(one, source, seasons=with_commas(one.seasons))


class Tournament(d.Subject):
    """The tournament's seasons and divisions, and each raid difficulty's loot, roster and changes."""

    place = d.Place("Tournament")

    seasons = d.Table(
        tournament.TournamentSeasonListingRepo, key="season", row=SeasonShown, caption="Seasons", form="table",
        written=("major_winner", "gold_winner", "raid_first"),
        columns=[
            col.amount("Season", "season"),
            col.plain(headed("Start"), "start", empty="Not recorded"),
            col.plain(headed("End"), "end"),
            col.plain("Major Championship Winner", "major_winner", empty=""),
            col.plain("Gold Division Winner", "gold_winner", empty=""),
            col.plain("Raid First Places", "raid_first", empty=""),
        ],
    )
    raid_seasons = d.Table(
        tournament.TournamentRaidSeasonsRepo, key="raid", row=RaidSeasonsShown, caption="Raids by Season",
        form="table", written=("seasons",),
        columns=[
            col.plain("Raid", "raid"),
            col.plain("Difficulty", "difficulty"),
            col.plain("Seasons", "seasons", empty="Not recorded"),
        ],
    )
    divisions = d.Table(
        tournament.TournamentDivisionStandingRepo, key="name", caption="Divisions, Season {season}", form="table",
        columns=[
            col.plain("Division", "name"),
            col.number("Points Needed", "points", commas=True),
        ],
    )
    loot = d.Table(
        tournament.TournamentRaidRewardRepo, key="name", hidden=("date",), filters=("difficulty",),
        caption="{raid} Loot", form="table",
        columns=[
            col.picture("Pet", file=PICTURE, size=48, name="name", id="picture"),
            col.chance("Chance per Win", "chance"),
        ],
    )
    raids = d.Values(tournament.TournamentRaidSummaryRepo, table="loot", one=True, under="")
    roster = d.Table(
        tournament.TournamentRosterRepo, key="entry", hidden=("name",), filters=("difficulty",),
        caption="{raid} Roster", form="table",
        columns=[
            col.picture("Pet", file=PICTURE, size=40, name="entry", id="picture"),
            col.amount("Count", "count"),
        ],
    )
    odds = d.Table(
        tournament.TournamentRaidOddsRepo, key="power", filters=("difficulty",), caption="{raid} Win Chance",
        form="table",
        columns=[
            col.amount("Total Pet Power", "power"),
            col.spread("chances", heads=PET_HEADS, each=col.chance(), empty="&mdash;"),
        ],
    )
    changes = d.Table(
        tournament.TournamentLootChangeRepo, key="date", filters=("difficulty",), caption="{difficulty} Loot Changes",
        form="table", skip_empty=True,
        columns=[
            col.plain("From", "date"),
            col.list_of("Loot", "loot", col.plain(field="name", then=[col.chance(field="chance", before=": ")])),
        ],
    )

    updates = d.Values(server.TournamentReadingRepo, table="updates", one=True, row=ReadingShown)
