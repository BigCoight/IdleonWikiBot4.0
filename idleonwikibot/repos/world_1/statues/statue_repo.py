"""Statue."""

from __future__ import annotations

from idleonwikibot.models.world_1.statues.statue import StatueData
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.section import Section


class StatueRepo(Repository[StatueData]):
    rows = Section(StatueData, "StatueInfo")
    place = Place("Statues")
