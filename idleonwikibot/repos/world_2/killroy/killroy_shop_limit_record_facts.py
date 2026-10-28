"""The ``killroy_shop_limits`` code fact as a repository of one row."""

from __future__ import annotations

from idleonwikibot.facts.world_2.killroy.killroy_shop_limits import (
    KILLROY_SHOP_LIMITS,
    KillroyShopLimitRecord,
)
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.published import OneRowFacts


class KillroyShopLimitRecordFacts(OneRowFacts[KillroyShopLimitRecord]):
    """``killroy_shop_limits``, published as one row, ``limits``: the Killroy Skull Shop offer sold
    only so many times a week.
    """

    source_fact = KILLROY_SHOP_LIMITS
    key = "limits"
    place = Place("Killroy")
