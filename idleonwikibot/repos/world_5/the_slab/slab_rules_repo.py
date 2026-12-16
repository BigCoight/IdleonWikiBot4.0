"""The Slab's loose constants: what it does not count."""

from __future__ import annotations

from idleonwikibot.models.world_5.the_slab.slab_rules import SlabRules
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.rules_repository import RulesRepository
from idleonwikibot.repos.plumbing.game_lists.rando_list_repo import listed

#: The one row.
ONLY = "slab"


class SlabRulesRepo(RulesRepository[SlabRules]):
    """The Slab's loose constants: what it does not count.

    One row, ``slab``. A value whose entry the build lacks is left empty and
    reported.
    """

    sections = ("RANDOlist",)
    place = Place("The Slab", plumbing=True)

    def build(self) -> None:
        self.add(
            ONLY,
            SlabRules(
                ignored_items=[str(one) for one in (listed(self, "looty_ignore") or [])],
                removed_items=[str(one) for one in self._entry("RANDOlist", 103)],
            ),
        )
