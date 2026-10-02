"""What the Royal Armory's upgrade texts are filled with, read out of the game's code."""

from __future__ import annotations

from idleonwikibot.models.world7.armory_fills import ArmoryFills
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.code_facts import FACTS, code_fact

#: What the record is filed under inside the section.
FACT = "armory_fills"

#: The one row.
ONLY = "armory"


class ArmoryFillsRepo(Repository[ArmoryFills]):
    """The Armory screen's `$` branches and the constants they compute from:
    one row, ``armory``, from the ``armory_fills`` code fact.

    The screen fills `{` with an upgrade's bonus, its level times
    ``ArmoryUpg`` column 5, and `}` with one plus that in hundredths; those need
    nothing here. `$` is computed per upgrade row, and :class:`ArmoryFills`
    names each row the screen has a branch for and each constant a branch
    reads (a Worker's base 50%, a Militia's 4,000 monsters an hour ...).

    A build extracted before the fact existed holds nothing here.
    """

    sections = (FACTS,)
    category = "Worlds/7"

    def build(self) -> None:
        found = code_fact(self, FACT)
        if found is None:
            return
        try:
            fills = ArmoryFills(**found)
        except ValueError as error:
            self.version.problem(f"{FACT}: {error}")
            return
        self.add(ONLY, fills)
