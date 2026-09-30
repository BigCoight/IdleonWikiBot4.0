"""The Research level each Minehead upgrade needs, read out of the game's code."""

from __future__ import annotations

from idleonwikibot.models.world7.minehead_rules import MineheadRules
from idleonwikibot.repos.base import Repository

#: What the record is filed under inside the section.
FACT = "minehead_rules"

#: The one row.
ONLY = "minehead"

#: The `Research` entry holding each floor's board size.
BOARDS = 9


class MineheadRulesRepo(Repository[MineheadRules]):
    """The Research level each Minehead upgrade needs, from
    ``_customBlock_Minehead("UpgLvREQ")``: one row, ``minehead``, from the
    ``minehead_rules`` code fact.

    Upgrade ``t`` needs ``base + step * t``, plus one for every ``every`` and
    every ``every_2`` upgrades before it (``MineheadRules.research_level``).

    A build extracted before the fact existed holds nothing here.
    """

    sections = ("_customblocks", "Research")
    columns_from = "_customblocks"
    category = "Worlds/7"

    def build(self) -> None:
        if not self.sections_present():
            return
        found = self.section("_customblocks").get(FACT)
        if found is None:
            self.version.problem(f"{FACT} is not in _customblocks; the Minehead Research levels were not read")
            return
        research = self.section("Research")
        boards = research[BOARDS] if len(research) > BOARDS else []
        if not boards:
            self.version.problem(f"Research has no entry {BOARDS}; no board sizes")
        sizes = [[int(side) for side in str(one).split(",")] for one in boards]
        self.add(ONLY, MineheadRules(**found, board_sizes=sizes))
