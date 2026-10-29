"""GamingBox."""

from __future__ import annotations

from idleonwikibot.models.world_5.gaming.gaming_box import GamingBox
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import Section
from idleonwikibot.repos._core.places import Place


class GamingBoxRepo(Repository[GamingBox]):
    rows = Section(GamingBox, "GamingBoxes")
    place = Place("Gaming", plumbing=True)

    def build(self) -> None:
        self.add_rows(self.rows, key="name")
