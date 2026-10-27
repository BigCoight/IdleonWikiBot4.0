"""The Slab's loose constants: what it does not count."""

from __future__ import annotations

from idleonwikibot.models.world5.slab_rules import SlabRules
from idleonwikibot.repos.misc.rando_list_repo import listed
from idleonwikibot.repos.places import Place
from idleonwikibot.repos.rules_repository import RulesRepository

#: The one row.
ONLY = "slab"


class SlabRulesRepo(RulesRepository[SlabRules]):
    """The Slab's loose constants: what it does not count.

    One row, ``slab``. A value whose entry the build lacks is left empty and
    reported.
    """

    sections = ("RANDOlist",)
    place = Place("The Slab")

    def build(self) -> None:
        self.add(
            ONLY,
            SlabRules(
                ignored_items=[str(one) for one in (listed(self, "looty_ignore") or [])],
                removed_items=[str(one) for one in self._entry("RANDOlist", 103)],
            ),
        )
