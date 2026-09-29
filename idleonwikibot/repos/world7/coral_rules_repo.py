"""The Coral Kid's and Dancing Coral's rules, read out of the game's code."""

from __future__ import annotations

from idleonwikibot.models.world7.coral_rules import CoralRules
from idleonwikibot.repos.base import Repository

#: What the record is filed under inside the section.
FACT = "coral_rules"

#: The one row.
ONLY = "coral"


class CoralRulesRepo(Repository[CoralRules]):
    """`_customblocks` ``coral_rules``: one row.

    A build extracted before the fact existed holds nothing here.
    """

    sections = ("_customblocks",)
    category = "Worlds/7"

    def build(self) -> None:
        if not self.sections_present():
            return
        found = self.section().get(FACT)
        if found is None:
            self.version.problem(f"{FACT} is not in _customblocks; the Coral Kid's rules were not read")
            return
        self.add(ONLY, CoralRules(**found))
