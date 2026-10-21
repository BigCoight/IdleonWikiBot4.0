"""Dungeons' loose constants: ranks, equipment families, and the book gates."""

from __future__ import annotations

from typing import Any

from idleonwikibot.models.dungeons.dungeon_rules import DungeonRules
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.misc.rando_list_repo import listed
from idleonwikibot.repos.places import Place

#: The one row.
ONLY = "dungeon"


class DungeonRulesRepo(Repository[DungeonRules]):
    """Dungeons' loose constants: ranks, equipment families, and the book gates.

    One row, ``dungeon``. A value whose entry the build lacks is left empty and
    reported.
    """

    sections = ("RANDOlist",)
    place = Place("Dungeons")

    def build(self) -> None:
        self.add(
            ONLY,
            DungeonRules(
                credits_per_rank=[float(one) for one in (listed(self, "dcredits_to_rank") or [])],
                equipment_families=[str(one) for one in (listed(self, "prefix_dung_items") or [])],
                book_talents=[int(float(one)) for one in (listed(self, "id_talent_books_from_flurbo") or [])],
            ),
        )

    def _entry(self, section: str, index: int) -> list[Any]:
        """Entry ``index`` of ``section``, or empty with a problem recorded."""
        found: list[Any] = self.section(section)
        if index >= len(found):
            self.version.problem(f"{section} has no entry {index}")
            return []
        return list(found[index])
