"""The size of each bonus Poppy's bonus upgrades grant, from ``DNSM.h.RooBonus`` (:mod:`facts.shapes.cycled`)."""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact
from idleonwikibot.facts.shapes.cycled import CycledBonuses, cycled_bonuses
from idleonwikibot.repos._core.places import Place

POPPY_BONUSES = Fact(
    name="poppy_bonuses",
    at=WHOLE_FILE,
    about="the size of each bonus Poppy's bonus upgrades grant, and how the levels cycle",
    read=cycled_bonuses("RooBonus"),
    gives=CycledBonuses,
    place=Place("Poppy"),
)
