"""The ``tempest_drops`` code fact as a repository of one row."""

from __future__ import annotations

from idleonwikibot.facts.enemies.tempest_drops import TEMPEST_DROPS
from idleonwikibot.models.enemies.tempest_drops import TempestDrops
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.published import OneRowFacts


class TempestDropsFacts(OneRowFacts[TempestDrops]):
    """``tempest_drops``, published as one row, ``tempest``: what a monster drops in Tempest Form:
    dust, weapon and ring by its coins, and each drop's chance.
    """

    source_fact = TEMPEST_DROPS
    key = "tempest"
    place = Place("Enemies")
