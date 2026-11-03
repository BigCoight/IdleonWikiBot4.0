"""DungeonCurrencyPickup."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model


class DungeonCurrencyPickup(Model):
    """The ``dungeon_currency_pickup`` record: each dungeon currency's item and the ``DungeonCalc``
    branch its dropped amount is multiplied by, with the argument it is called with."""

    credit: str
    credit_rule: str
    credit_argument: int
    flurbo: str
    flurbo_rule: str
    flurbo_argument: int
