"""The Wind Walker's rules, read out of the game's code."""

from __future__ import annotations

from idleonwikibot.models.misc.windwalker_rules import WindwalkerRules
from idleonwikibot.repos.base import Repository

#: What the record is filed under inside the section.
FACT = "windwalker_rules"

#: The one row.
ONLY = "windwalker"


class WindwalkerRulesRepo(Repository[WindwalkerRules]):
    """`_customblocks` ``windwalker_rules``: one row.

    A build extracted before the fact existed holds nothing here.
    """

    sections = ("_customblocks",)
    category = "Misc"

    def build(self) -> None:
        if not self.sections_present():
            return
        found = self.section().get(FACT)
        if found is None:
            self.version.problem(f"{FACT} is not in _customblocks; the Wind Walker's rules were not read")
            return
        self.add(ONLY, WindwalkerRules(**found))
