"""How Sneaking's charms and gemstones grow, read out of the game's code."""

from __future__ import annotations

from idleonwikibot.models.world6.sneaking_rules import SneakingRules
from idleonwikibot.repos.base import Repository

#: What the record is filed under inside the section.
FACT = "sneaking_charm_rule"

#: The one row.
ONLY = "sneaking"


class SneakingRulesRepo(Repository[SneakingRules]):
    """`_customblocks` ``sneaking_charm_rule``: one row.

    A build extracted before the fact existed holds nothing here.
    """

    sections = ("_customblocks",)
    category = "Worlds/6"

    def build(self) -> None:
        if not self.sections_present():
            return
        found = self.section().get(FACT)
        if found is None:
            self.version.problem(f"{FACT} is not in _customblocks; the charms' growth was not read")
            return
        self.add(ONLY, SneakingRules(**found))
