"""What chopping in Grandfrog's Gazebo summons, stage by stage."""

from __future__ import annotations

from idleonwikibot.models.dungeons.frog_chop_summon import FrogChopSummon
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.code_facts import FACTS, code_fact

FACT = "frog_cauldron"

#: The key of the arm for every stage the chain does not name.
OTHER = "other"


class FrogChopSummonRepo(Repository[FrogChopSummon]):
    """``_customblocks.frog_cauldron``'s ChopTree arms, keyed by stage, or ``other``.

    The chain tests the stages from the last; its fallback arm, ``other``,
    answers the first stage and every stage past the last it names.
    """

    sections = (FACTS,)
    category = "Dungeon"

    def build(self) -> None:
        found = code_fact(self, FACT)
        if found is None:
            return
        for chop in found["chops"]:
            try:
                row = FrogChopSummon.model_validate(chop)
            except ValueError as error:
                self.version.problem(f"{FACT} chop {chop.get('stage')}: {error}")
                continue
            self.add(OTHER if row.stage is None else str(row.stage), row)
