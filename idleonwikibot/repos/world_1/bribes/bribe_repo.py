"""Bribe."""

from __future__ import annotations

from idleonwikibot.models.world_1.bribes.bribe import Bribe
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.section import Section


class BribeRepo(Repository[Bribe]):
    rows = Section(Bribe, "BribeDescriptions")
    place = Place("Bribes")
    row_key = "name"
