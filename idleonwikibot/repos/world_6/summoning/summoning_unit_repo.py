"""SummonUnit."""

from __future__ import annotations

from idleonwikibot.models.world_6.summoning.summoning_unit import SummoningUnit
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.section import Section


class SummoningUnitRepo(Repository[SummoningUnit]):
    rows = Section(SummoningUnit, "SummonUnits")
    place = Place("Summoning", plumbing=True)
