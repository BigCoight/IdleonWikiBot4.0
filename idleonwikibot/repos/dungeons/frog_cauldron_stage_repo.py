"""Grandfrog's cauldron, stage by stage."""

from __future__ import annotations

from idleonwikibot.models.dungeons.frog_cauldron_stage import (
    FrogCauldronStage,
    FrogIngredient,
)
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.code_facts import FACTS, code_fact

FACT = "frog_cauldron"

#: The parts' item ids: this, then the part's number.
PART = "DungeonA"


class FrogCauldronStageRepo(Repository[FrogCauldronStage]):
    """``_customblocks.frog_cauldron``'s stages, keyed by the stage.

    A stage's counts are the ones the dungeon sets in the slots the cauldron's
    summons spend at that stage; see :mod:`facts.dungeons.frog_cauldron`.
    """

    sections = (FACTS,)
    category = "Dungeon"

    def build(self) -> None:
        found = code_fact(self, FACT)
        if found is None:
            return
        for stage in found["stages"]:
            try:
                row = FrogCauldronStage(
                    stage=stage["stage"],
                    ingredients=[
                        FrogIngredient(part=one["part"], item=f"{PART}{one['part']}", count=one["count"])
                        for one in stage["ingredients"]
                    ],
                )
            except ValueError as error:
                self.version.problem(f"{FACT} stage {stage.get('stage')}: {error}")
                continue
            self.add(str(row.stage), row)
