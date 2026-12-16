"""TournamentRaid, TournamentSeasonListing, TournamentRaidSeasons, TournamentDivisionStanding, TournamentRaidReward,
TournamentRaidSummary, TournamentRosterEntry, TournamentRaidOdds, TournamentLootShare, TournamentLootChange."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, TitleText


class TournamentRaid(Model):
    """One raid difficulty, easiest first: the screen's label for it (title-cased) and its raid's name."""

    difficulty: TitleText
    raid: str


class TournamentSeasonListing(Model):
    """One tournament season: its start and end (ISO 8601 UTC; no start where the season before it was never
    recorded)."""

    season: Count
    start: str | None
    end: str | None


class TournamentRaidSeasons(TournamentRaid):
    """A raid difficulty and the seasons with a recorded day whose loot and roster equal its newest day's."""

    seasons: list[int]


class TournamentDivisionStanding(Model):
    """One open division and the points it needs in ``season``, the newest season that recorded them."""

    name: str
    points: int
    season: Count | None


class TournamentRaidReward(TournamentRaid):
    """One companion a raid difficulty rewards on its newest day, its chance per win, and the day's US Pacific
    date."""

    name: str
    chance: float
    date: str | None


class TournamentRaidSummary(Model):
    """Every raid difficulty, and the US Pacific date of the newest day its loot was read."""

    raids: list[TournamentRaid]
    date: str | None


class TournamentRosterEntry(TournamentRaid):
    """One companion (``entry``: its name, with a ``+`` for its upgraded copy) in a raid difficulty's newest
    roster, and how many of it."""

    entry: str
    name: str
    count: int


class TournamentRaidOdds(TournamentRaid):
    """A raid difficulty's chance to be won by each number of pets sharing ``power`` (None where it is too small to
    show)."""

    power: int
    chances: list[float | None]


class TournamentLootShare(Model):
    """One companion of a day's raid loot, and its chance per win."""

    name: str
    chance: float


class TournamentLootChange(Model):
    """A recorded day (its US Pacific date) a raid difficulty's loot differed from the day recorded before it."""

    difficulty: TitleText
    date: str | None
    loot: list[TournamentLootShare]
