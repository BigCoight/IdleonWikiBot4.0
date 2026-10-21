"""The Slab's loose constants: what it does not count."""

from __future__ import annotations

from typing import Any

from idleonwikibot.models.world5.slab_rules import SlabRules
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.misc.rando_list_repo import listed
from idleonwikibot.repos.places import Place

#: The one row.
ONLY = "slab"


class SlabRulesRepo(Repository[SlabRules]):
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

    def _entry(self, section: str, index: int) -> list[Any]:
        """Entry ``index`` of ``section``, or empty with a problem recorded."""
        found: list[Any] = self.section(section)
        if index >= len(found):
            self.version.problem(f"{section} has no entry {index}")
            return []
        return list(found[index])
