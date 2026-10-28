"""Grandfrog's cauldron, stage by stage."""

from __future__ import annotations

from idleonwikibot.facts.world_1.dungeons.frog_cauldron import FROG_CAULDRON
from idleonwikibot.models.world_1.dungeons.frog_cauldron_stage import (
    FrogCauldronStage,
    FrogIngredient,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place

#: The parts' item ids: this, then the part's number.
PART = "DungeonA"


class FrogCauldronStageFacts(Repository[FrogCauldronStage]):
    """``_customblocks.frog_cauldron``'s stages, keyed by the stage.

    A stage's counts are the ones the dungeon sets in the slots the cauldron's
    summons spend at that stage; see :mod:`facts.world_1.dungeons.frog_cauldron`.
    """
    place = Place("Dungeons")

    def build(self) -> None:
        found = self.fact(FROG_CAULDRON)
        if found is None:
            return
        for stage in found.stages:
            try:
                row = FrogCauldronStage(
                    stage=stage.stage,
                    ingredients=[
                        FrogIngredient(part=one.part, item=f"{PART}{one.part}", count=one.count)
                        for one in stage.ingredients
                    ],
                )
            except ValueError as error:
                self.version.problem(f"{FROG_CAULDRON.name} stage {stage.stage}: {error}")
                continue
            self.add(str(row.stage), row)
