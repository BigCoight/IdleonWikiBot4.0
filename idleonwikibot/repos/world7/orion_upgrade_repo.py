"""Orion's upgrades: the first nine rows of the ``Owlz`` table.

Orion and Poppy share one section, and the row where one ends and the other
begins is the fork's split, matching the game's own UI grouping. It is stated
here, once, and Poppy's repository imports it -- so the two can never disagree
about where the boundary is.
"""

from __future__ import annotations

from idleonwikibot.models.world7.owl_upgrade import OwlUpgrade, upgrade_from_row
from idleonwikibot.repos.base import Repository

#: Where Orion's upgrades end and Poppy's begin.
POPPY_STARTS_AT = 9


class OrionUpgradeRepo(Repository[OwlUpgrade]):
    sections = ("Owlz",)
    category = "Worlds/7"

    def build(self) -> None:
        for index, row in enumerate(self.section()[:POPPY_STARTS_AT]):
            try:
                self.add(str(index), upgrade_from_row(row))
            except (ValueError, IndexError) as error:
                self.version.problem(f"Owlz row {index}: {error}")
