"""What Bubba's upgrade texts are filled with, read out of the game's code."""

from __future__ import annotations

from idleonwikibot.models.world7.bubba_fills import BubbaFills
from idleonwikibot.repos.base import Repository

#: What the record is filed under inside the section.
FACT = "bubba_fills"

#: The one row.
ONLY = "bubba"


class BubbaFillsRepo(Repository[BubbaFills]):
    """`_customblocks` ``bubba_fills``: one row.

    A build extracted before the fact existed holds nothing here.
    """

    sections = ("_customblocks",)
    category = "Worlds/7"

    def build(self) -> None:
        if not self.sections_present():
            return
        found = self.section().get(FACT)
        if found is None:
            self.version.problem(f"{FACT} is not in _customblocks; Bubba's upgrade texts were not read")
            return
        self.add(ONLY, BubbaFills(**found))
