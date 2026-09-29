"""The Research level each Minehead upgrade needs, read out of the game's code."""

from __future__ import annotations

from idleonwikibot.models.world7.minehead_rules import MineheadRules
from idleonwikibot.repos.base import Repository

#: What the record is filed under inside the section.
FACT = "minehead_rules"

#: The one row.
ONLY = "minehead"


class MineheadRulesRepo(Repository[MineheadRules]):
    """`_customblocks` ``minehead_rules``: one row.

    A build extracted before the fact existed holds nothing here.
    """

    sections = ("_customblocks",)
    category = "Worlds/7"

    def build(self) -> None:
        if not self.sections_present():
            return
        found = self.section().get(FACT)
        if found is None:
            self.version.problem(f"{FACT} is not in _customblocks; the Minehead Research levels were not read")
            return
        self.add(ONLY, MineheadRules(**found))
