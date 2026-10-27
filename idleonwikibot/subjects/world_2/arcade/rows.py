"""The rows of ``Module:Arcade/data.json``, one model per table."""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.wiki.row import Row


class ArcadeBonusVersion(Row):
    """A bonus as an earlier build showed it, through the last rotation that showed it: the
    fields that differ from today's."""

    through: int
    bonus: str | None = None
    effect: str | None = None
    unit: str | None = None
    is_percent: int | None = None
    max_bonus: float | None = None
    func: str | None = None
    x1: float | None = None
    x2: float | None = None
    curve: dict[str, Any] | None = None


#: The fields of a bonus a build can change, and so the fields its history keeps.
VERSIONED = tuple(name for name in ArcadeBonusVersion.model_fields if name != "through")


class ArcadeBonusRow(Row):
    """A bonus the gold ball shop sells (``arcade_shop_rows`` says what each field is)."""

    order: int
    bonus: str
    effect: str
    unit: str
    is_percent: int
    max_bonus: float | None
    max_level: int
    top_level: int
    top_bonus: float | None
    cost_to_max: int
    cost_formula: str
    func: str
    x1: float | None
    x2: float | None
    curve: dict[str, Any] | None
    history: list[ArcadeBonusVersion] = []


class ArcadeGrantItemRow(Row):
    """An item a reward hands out, with its share of the reward where it is one of several."""

    item: str
    count: int
    share: float


class ArcadeRewardRow(Row):
    """A reward a bucket draws, and what it hands out."""

    id: str
    picture: int
    #: How much one payout gives: a number on most rows, ``50xLV`` where it scales with a level.
    amount: str | None
    chance: float
    items: list[ArcadeGrantItemRow] = []
    slots: list[int] = []
    currencies: list[str] = []
    gems: bool = False
    money: bool = False
    placed: str | None = None
    portal: str | None = None
    #: Where the bucket's panel shows another chance, or none.
    panel_note: str | None = None


class ArcadeBucketRow(Row):
    """A bucket's rewards, in the order its code draws them."""

    tier: int
    name: str | None
    rewards: list[ArcadeRewardRow]


class ArcadeOddsItemRow(Row):
    """One item of a reward that hands out one of several, at its own expected count."""

    item: str
    per_launch: float


class ArcadeOddsRow(Row):
    """A reward's expected count per ball launched."""

    id: str
    picture: int
    per_launch: float
    items: list[ArcadeOddsItemRow] = []


class ArcadeBeyondRow(Row):
    """A level past the gold balls: its price, its currency and the bonus's multiplier there."""

    level: int
    price: float
    currency: str
    multiplier: float
