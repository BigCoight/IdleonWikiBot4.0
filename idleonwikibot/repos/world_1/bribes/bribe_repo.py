"""Bribe."""

from __future__ import annotations

from idleonwikibot.models.world_1.bribes.bribe import Bribe
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import Section
from idleonwikibot.repos._core.places import Place


class BribeRepo(Repository[Bribe]):
    rows = Section(Bribe, "BribeDescriptions")
    place = Place("Bribes")

    def build(self) -> None:
        self.add_rows(self.rows, key="name")
