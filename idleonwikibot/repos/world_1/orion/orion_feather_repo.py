"""Feather."""

from __future__ import annotations

from idleonwikibot.models.world_1.orion.orion_feather import OrionFeather
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import Section
from idleonwikibot.repos._core.places import Place


class OrionFeatherRepo(Repository[OrionFeather]):
    rows = Section(OrionFeather, "Owlz")
    place = Place("Orion")

    def build(self) -> None:
        self.add_rows(self.rows, key="name")
