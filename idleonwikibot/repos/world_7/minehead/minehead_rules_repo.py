"""The Research level each Minehead upgrade needs, read out of the game's code."""

from __future__ import annotations

from idleonwikibot.facts.world_7.minehead.minehead_rules import MINEHEAD_RULES
from idleonwikibot.models._core.plain_values import Texts, values_by_position
from idleonwikibot.models.world_7.minehead.minehead_rules import MineheadRules
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.overrides import section_index
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.section import Section

#: The one row.
ONLY = "minehead"

#: The `Research` entry holding each floor's board size.
BOARDS = section_index("Research", "TotalTiles")


class MineheadRulesRepo(Repository[MineheadRules]):
    """The Research level each Minehead upgrade needs, from
    ``_customBlock_Minehead("UpgLvREQ")``: one row, ``minehead``, from the
    ``minehead_rules`` code fact.

    Upgrade ``t`` needs ``base + step * t``, plus one for every ``every`` and
    every ``every_2`` upgrades before it (``MineheadRules.research_level``).

    A build extracted before the fact existed holds nothing here.
    """

    sections = ("Research",)
    research_lists = Section(Texts, "Research")
    columns_from = "_customblocks"
    place = Place("Minehead", plumbing=True)

    def build(self) -> None:
        found = self.fact(MINEHEAD_RULES)
        if found is None:
            return
        research = values_by_position(self.research_lists)
        boards = research[BOARDS] if len(research) > BOARDS else []
        if not boards:
            self.version.problem(f"Research has no entry {BOARDS}; no board sizes")
        sizes = [[int(side) for side in str(one).split(",")] for one in boards]
        self.add(ONLY, MineheadRules(
            base=found.base,
            step=found.step,
            every=found.every,
            every_2=found.every_2,
            board_sizes=sizes,
        ))
