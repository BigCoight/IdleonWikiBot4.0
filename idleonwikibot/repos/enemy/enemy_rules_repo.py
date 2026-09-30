"""What the game's code decides about monsters, read out of the code."""

from __future__ import annotations

from idleonwikibot.models.enemy.enemy_rules import EnemyRules
from idleonwikibot.repos.base import Repository

#: What the record is filed under inside the section.
FACT = "enemy_rules"

#: The one row.
ONLY = "enemies"


class EnemyRulesRepo(Repository[EnemyRules]):
    """`_customblocks` ``enemy_rules``: one row.

    A build extracted before the fact existed holds nothing here.
    """

    sections = ("_customblocks",)
    category = "Enemies"

    def build(self) -> None:
        if not self.sections_present():
            return
        found = self.section().get(FACT)
        if found is None:
            self.version.problem(f"{FACT} is not in _customblocks; the enemy rules were not read")
            return
        self.add(ONLY, EnemyRules(**found))

    def rules(self) -> EnemyRules | None:
        """The one row, or None for a build that predates the fact."""
        return self.get(ONLY)
