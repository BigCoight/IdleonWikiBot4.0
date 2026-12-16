"""Dungeons' loose constants: ranks, equipment families, and the book gates."""

from __future__ import annotations

from idleonwikibot.models.world_1.dungeons.dungeon_rules import DungeonRules
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.rules_repository import RulesRepository
from idleonwikibot.repos.plumbing.game_lists.rando_list_repo import listed

#: The one row.
ONLY = "dungeon"


class DungeonRulesRepo(RulesRepository[DungeonRules]):
    """Dungeons' loose constants: ranks, equipment families, and the book gates.

    One row, ``dungeon``. A value whose entry the build lacks is left empty and
    reported.
    """

    sections = ("RANDOlist",)
    place = Place("Dungeons", plumbing=True)

    def build(self) -> None:
        self.add(
            ONLY,
            DungeonRules(
                credits_per_rank=[float(one) for one in (listed(self, "dcredits_to_rank") or [])],
                equipment_families=[str(one) for one in (listed(self, "prefix_dung_items") or [])],
                book_talents=[int(float(one)) for one in (listed(self, "id_talent_books_from_flurbo") or [])],
            ),
        )
