"""Orion's feather upgrades: his rows of the ``Owlz`` table; the rest are Poppy's."""

from __future__ import annotations

from idleonwikibot.models._core.plain_values import Texts
from idleonwikibot.models.world_1.orion.orion_feather import OrionFeather
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.section import Section
from idleonwikibot.repos.world_1.orion.orion_upgrade_repo import POPPY_STARTS_AT


class OrionFeatherRepo(Repository[OrionFeather]):
    owls = Section(Texts, "Owlz")
    columns_from = "Owlz"
    place = Place("Orion")

    def build(self) -> None:
        for index, owl in self.owls.items():
            if index >= POPPY_STARTS_AT:
                continue
            try:
                feather = OrionFeather.from_row(owl.values)
                self.add(str(feather.name), feather)
            except (ValueError, IndexError) as error:
                self.version.problem(f"Owlz row {index}: {error}")
