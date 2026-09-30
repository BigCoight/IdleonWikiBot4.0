"""What a monster drops for the three Master Classes, read out of the game's code."""

from __future__ import annotations

from idleonwikibot.models.enemy.class_drops import ClassDrops
from idleonwikibot.repos.base import Repository

#: What the record is filed under inside the section.
FACT = "class_drops"

#: The one row.
ONLY = "classes"


class ClassDropsRepo(Repository[ClassDrops]):
    """`_customblocks` ``class_drops``: one row.

    A build extracted before the fact existed holds nothing here.
    """

    sections = ("_customblocks",)
    category = "Enemies"

    def build(self) -> None:
        if not self.sections_present():
            return
        found = self.section().get(FACT)
        if found is None:
            self.version.problem(f"{FACT} is not in _customblocks; the class drops were not read")
            return
        self.add(ONLY, ClassDrops(**found))

    def rules(self) -> ClassDrops | None:
        """The one row, or None for a build that predates the fact."""
        return self.get(ONLY)
