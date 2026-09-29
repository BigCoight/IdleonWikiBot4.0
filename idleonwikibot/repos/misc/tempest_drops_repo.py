"""What a monster drops in Tempest Form, read out of the game's code."""

from __future__ import annotations

from idleonwikibot.models.misc.tempest_drops import TempestDrops
from idleonwikibot.repos.base import Repository

#: What the record is filed under inside the section.
FACT = "tempest_drops"

#: The one row.
ONLY = "tempest"


class TempestDropsRepo(Repository[TempestDrops]):
    """`_customblocks` ``tempest_drops``: one row.

    A build extracted before the fact existed holds nothing here.
    """

    sections = ("_customblocks",)
    category = "Misc"

    def build(self) -> None:
        if not self.sections_present():
            return
        found = self.section().get(FACT)
        if found is None:
            self.version.problem(f"{FACT} is not in _customblocks; the Tempest drops were not read")
            return
        self.add(ONLY, TempestDrops(**found))
