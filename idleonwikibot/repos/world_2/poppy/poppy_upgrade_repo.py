"""Poppy's upgrades: the rest of the ``Owlz`` table.

Keyed by the row's position in the whole section rather than by its position in
Poppy's own slice, so a key means the same thing in both repositories.
"""

from __future__ import annotations

from idleonwikibot.models._core.owl_upgrade import OwlUpgrade, upgrade_from_row
from idleonwikibot.models._core.plain_values import Texts
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import Section
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.world_1.orion.orion_upgrade_repo import POPPY_STARTS_AT


class PoppyUpgradeRepo(Repository[OwlUpgrade]):
    owls = Section(Texts, "Owlz")
    place = Place("Poppy")

    def build(self) -> None:
        for index, owl in self.owls.items():
            if index < POPPY_STARTS_AT:
                continue
            row = owl.values
            try:
                self.add(str(index), upgrade_from_row(row))
            except (ValueError, IndexError) as error:
                self.version.problem(f"Owlz row {index}: {error}")
