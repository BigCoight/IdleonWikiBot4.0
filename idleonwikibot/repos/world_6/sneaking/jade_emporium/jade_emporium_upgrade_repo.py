"""JadeUpgrade."""

from __future__ import annotations

from idleonwikibot.models.world_6.sneaking.jade_emporium.jade_emporium_upgrade import (
    JadeEmporiumUpgrade,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import Section
from idleonwikibot.repos._core.places import Place


class JadeEmporiumUpgradeRepo(Repository[JadeEmporiumUpgrade]):
    rows = Section(JadeEmporiumUpgrade, "JadeUpg")
    place = Place("Sneaking", "Jade Emporium")

    def build(self) -> None:
        self.add_rows(self.rows, key="name")
