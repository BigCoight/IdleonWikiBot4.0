"""The Royal Armory upgrades the game's code reads by a written index."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model


class RoyalArmoryReads(Model):
    """The ``royal_armory_reads`` record."""

    #: Each upgrade's row the code reads, by its bonus or its level, at a written index.
    read: list[int]
    #: Every place (``<behaviour>.<method>``) holding one of those reads.
    places: list[str]
