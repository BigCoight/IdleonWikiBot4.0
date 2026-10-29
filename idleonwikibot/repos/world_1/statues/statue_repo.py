"""Statue."""

from __future__ import annotations

from idleonwikibot.models.world_1.statues.statue import StatueData
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import Section
from idleonwikibot.repos._core.places import Place


class StatueRepo(Repository[StatueData]):
    rows = Section(StatueData, "StatueInfo")
    place = Place("Statues")

    def build(self) -> None:
        self.add_rows(self.rows)
