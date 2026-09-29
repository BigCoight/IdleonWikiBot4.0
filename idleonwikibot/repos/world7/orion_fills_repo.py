"""What Orion's upgrade texts are filled with, read out of the game's code."""

from __future__ import annotations

from idleonwikibot.models.world7.orion_fills import OrionFills
from idleonwikibot.repos.base import Repository

#: What the record is filed under inside the section.
FACT = "orion_fills"

#: The one row.
ONLY = "orion"


class OrionFillsRepo(Repository[OrionFills]):
    """The numbers Orion's upgrade texts are filled with, from Orion's screen: one
    row, ``orion``, from the ``orion_fills`` code fact.

    ``per_level`` is each upgrade's ``}`` per level; ``discount_per_level`` its
    ``@``, a discount per level; ``restart_base`` the ``{`` restart multiplier,
    raised to the resets made plus one.

    A build extracted before the fact existed holds nothing here.
    """

    sections = ("_customblocks",)
    category = "Worlds/7"

    def build(self) -> None:
        if not self.sections_present():
            return
        found = self.section().get(FACT)
        if found is None:
            self.version.problem(f"{FACT} is not in _customblocks; Orion's upgrade texts were not read")
            return
        self.add(ONLY, OrionFills(**found))
