"""Sigil."""

from __future__ import annotations

from idleonwikibot.models.world_2.alchemy.sigils.alchemy_sigil import AlchemySigil
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import Section
from idleonwikibot.repos._core.places import Place


class AlchemySigilRepo(Repository[AlchemySigil]):
    rows = Section(AlchemySigil, "SigilDesc")
    place = Place("Alchemy", "Sigils")

    def build(self) -> None:
        self.add_rows(self.rows, key="name")
