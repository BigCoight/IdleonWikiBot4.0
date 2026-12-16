"""FriendBonusSummary."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import MonsterId


class FriendShareRow(Model):
    """``percent``% more of every bonus with a companion (its upgraded form where ``plus``)."""

    companion: MonsterId | None
    percent: float
    plus: bool


class FriendBonusSummary(Model):
    """The newest build's friend bonuses as a whole: the level the curve stops at, the server variable that
    lists the offered bonuses (None where the code lists them), and the companions' shares."""

    level_cap: float
    offered_by: str | None
    shares: list[FriendShareRow]
