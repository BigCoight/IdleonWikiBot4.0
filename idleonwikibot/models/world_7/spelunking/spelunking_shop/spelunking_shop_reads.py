"""Where the game's code reads each Spelunking shop upgrade's bonus."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model


class SpelunkingShopReads(Model):
    """The ``spelunking_shop_reads`` record."""

    #: Each upgrade's index to the places (``<behaviour>.<method>``) reading its bonus.
    reads: dict[str, list[str]]
