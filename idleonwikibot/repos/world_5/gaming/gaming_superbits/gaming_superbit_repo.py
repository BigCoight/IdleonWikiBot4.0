"""GamingSuperbits."""

from __future__ import annotations

from idleonwikibot.models.world_5.gaming.gaming_superbits.gaming_superbits import (
    GamingSuperbit,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import Section
from idleonwikibot.repos._core.places import Place


class GamingSuperbitRepo(Repository[GamingSuperbit]):
    rows = Section(GamingSuperbit, "GamingUpg")
    place = Place("Gaming", "Gaming Superbits")

    def build(self) -> None:
        for row in self.rows.values():
            # Keyed by its description, and a description a bit before it holds by
            # the bit's name as well: Snail Genesis and Snail Zenith share one, and a
            # bit the keyed view drops is one no bonus can reach.
            key = str(row.description)
            if self.get(key) is not None:
                key = f"{key} ({row.name})"
            self.add(key, row)
