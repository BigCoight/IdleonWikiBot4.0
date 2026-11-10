"""The server pass's documents as the extractor writes them: one reading, the recorded days, the boards.

A key a day was recorded without reads as empty, as the repositories reading the days each read it."""

from __future__ import annotations

from pydantic import Field

from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.columns import column

#: The section the server pass writes the `_vars` document as.
VARS = "_server_vars"


class ServerReading(Model):
    """One reading of a server document (``_vars``): its fields as the server holds them, each read by the
    model of what it is, :attr:`taken` when it was read and :attr:`updated` when the server says it changed."""

    fields: dict[str, Json]
    taken: str
    updated: str | None = None


class TournamentFields(Model):
    """The tournament document's fields, each under the server's letter; a field the server leaves out
    reads as empty, as the game reads it.

    ``C``, ``RC``, ``P``, ``Rbg`` and ``T`` are kept as the server holds them; nothing the bot publishes
    reads them.
    """

    #: ``I``: each shop slot's ``CompanionDB`` row.
    companions: list[int] = Field(default=[], alias="I")
    #: ``B``: each shop slot's price before any discount.
    base_prices: list[int] = Field(default=[], alias="B")
    #: ``A``: each shop slot's price today.
    prices: list[int] = Field(default=[], alias="A")
    #: ``LI``: each level-up slot's ``CompanionDB`` row.
    level_up_companions: list[int] = Field(default=[], alias="LI")
    #: ``LB``: each level-up slot's price before any discount.
    level_up_base_prices: list[int] = Field(default=[], alias="LB")
    #: ``LA``: each level-up slot's price today.
    level_up_prices: list[int] = Field(default=[], alias="LA")
    #: ``R``: each open division's points.
    division_points: list[int] = Field(default=[], alias="R")
    #: ``RR``: each raid difficulty's rewards, packed.
    raid_rewards: list[str] = Field(default=[], alias="RR")
    #: ``RL``: each raid difficulty's roster, packed.
    raid_lineups: list[str] = Field(default=[], alias="RL")
    #: ``RD``: the raid day.
    raid_day: int | None = Field(default=None, alias="RD")
    #: ``S``: the shop day.
    shop_day: int | None = Field(default=None, alias="S")
    c: bool | None = Field(default=None, alias="C")
    rc: bool | None = Field(default=None, alias="RC")
    p: list[str] = Field(default=[], alias="P")
    rbg: int | None = Field(default=None, alias="Rbg")
    t: int | None = Field(default=None, alias="T")


class TournamentReading(Model):
    """One reading of the tournament document: its fields, when it was read and when the server says it
    changed."""

    fields: TournamentFields
    taken: str
    updated: str | None = None


class TournamentDay(Model):
    """One recorded tournament day, under the server pass's short keys. A day recorded before the raids
    and seasons were kept has none of them."""

    #: The shop day.
    shop_day: int = Field(alias="day")
    #: When the day was read, UTC.
    taken: str = Field(alias="at")
    #: When the server says the document last changed.
    updated: str | None = Field(default=None, alias="upd")
    #: The shop's offers, ``[companion, base price, price]`` each.
    shop: list[list[int]] = []
    #: The companion level-ups, ``[companion, base price, price]`` each.
    lvl: list[list[int]] = []
    #: Each open division's points.
    r: list[int] = []
    #: The raid day.
    rd: int | None = None
    #: Each raid difficulty's rewards, packed.
    rr: list[str] = []
    #: Each raid difficulty's roster, packed.
    rl: list[str] = []
    #: The season's number, as the server writes it.
    season: str | None = None
    #: The season's end, in seconds since 1970 (``tgt_EoS``).
    eos: float | None = None
    #: ``tgt_req``, as the server holds it.
    req: list[int] = []
    #: ``GemPM_x``: what the Pet Mart's free gems are multiplied by that day.
    gem_pm: float | None = None
    t: int | None = None
    p: list[str] = []


class RaidDay(Model):
    """One day's raid strings and when they were read, from the live reading or a recorded day."""

    #: Each difficulty's packed strings: the rewards (``RR``) or the rosters (``RL``).
    strings: list[str]
    raid_day: int | None = None
    shop_day: int | None = None
    taken: str


class LeaderboardLine(Model):
    """One recorded read of one board: its places as the server lists them, read by
    :class:`LeaderboardPlace`."""

    #: ``T0``, ``R2``: the kind's letter and the division or tier index.
    board: str
    #: The tournament day or the raid day.
    day: int
    #: When the board was read, UTC.
    at: str
    #: Each place, ``[name, score, [pet numbers], power?]``.
    top: list[list[Json]]


class LeaderboardPlace(Model):
    """One place of a recorded board: the player, their score, their pets' numbers and a raid's Pet Power."""

    name: str = column(0)
    score: float = column(1)
    pets: list[int] = column(2)
    power: float | None = column(3, late=True)
