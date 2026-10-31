"""GamingBox."""

from __future__ import annotations

from idleonwikibot.models.world_5.gaming.gaming_box import GamingBox
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.section import Section


class GamingBoxRepo(Repository[GamingBox]):
    rows = Section(GamingBox, "GamingBoxes")
    place = Place("Gaming", plumbing=True)
    row_key = "name"
