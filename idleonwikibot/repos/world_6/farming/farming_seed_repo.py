"""SeedInfo."""

from __future__ import annotations

from idleonwikibot.models.world_6.farming.farming_seed import FarmingSeed
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.section import Section


class FarmingSeedRepo(Repository[FarmingSeed]):
    rows = Section(FarmingSeed, "SeedInfo")
    place = Place("Farming")
    row_key = "name"
