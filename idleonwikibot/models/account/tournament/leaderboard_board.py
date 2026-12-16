"""LeaderboardBoard, LeaderboardPet, LeaderboardPlace, LeaderboardPlayer, LeaderboardStanding, LeaderboardDay,
LeaderboardFirstScore, LeaderboardRecord."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count


class LeaderboardBoard(Model):
    """One recorded board (``T0``: a division, ``R0``: a raid tier) and the name the game gives it."""

    board: str
    board_name: str


class LeaderboardPet(Model):
    """One pet a place's entry lists, by its name."""

    name: str


class LeaderboardPlace(LeaderboardBoard):
    """One place of a board's newest recorded day (``slot``: ``board:place``)."""

    slot: str
    day: Count
    place: Count
    name: str
    score: float
    pet_power: float | None
    pets: list[LeaderboardPet]

    class Meta:
        hide = ("slot",)


class LeaderboardPlayer(LeaderboardBoard):
    """One player of a board (``slot``: ``board:name``): the days placed, the best place, the days first and the
    best score."""

    slot: str
    name: str
    placed: int
    best: int
    firsts: int
    top_score: float

    class Meta:
        hide = ("slot",)


class LeaderboardStanding(Model):
    """One place of a recorded day: its player and score."""

    name: str
    score: float


class LeaderboardDay(LeaderboardBoard):
    """One recorded day of a board (``slot``: ``board:day``) and its first three places, None where nobody held one."""

    slot: str
    day: Count
    first: LeaderboardStanding | None
    second: LeaderboardStanding | None
    third: LeaderboardStanding | None

    class Meta:
        hide = ("slot",)


class LeaderboardFirstScore(LeaderboardBoard):
    """The first place's score on one recorded day of a board (``slot``: ``board:day``)."""

    slot: str
    day: Count
    first_score: float

    class Meta:
        hide = ("slot",)


class LeaderboardRecord(Model):
    """How many days any board was recorded on."""

    days: int
