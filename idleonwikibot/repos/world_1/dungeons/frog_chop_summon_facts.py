"""What chopping in Grandfrog's Gazebo summons, stage by stage."""

from __future__ import annotations

from idleonwikibot.facts.world_1.dungeons.frog_cauldron import FROG_CAULDRON
from idleonwikibot.models.world_1.dungeons.frog_chop_summon import FrogChopSummon
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place

#: The key of the arm for every stage the chain does not name.
OTHER = "other"


class FrogChopSummonFacts(Repository[FrogChopSummon]):
    """``_customblocks.frog_cauldron``'s ChopTree arms, keyed by stage, or ``other``.

    The chain tests the stages from the last; its fallback arm, ``other``,
    answers the first stage and every stage past the last it names.
    """
    place = Place("Dungeons")

    def build(self) -> None:
        found = self.fact(FROG_CAULDRON)
        if found is None:
            return
        for chop in found.chops:
            try:
                row = FrogChopSummon.model_validate(chop)
            except ValueError as error:
                self.version.problem(f"{FROG_CAULDRON.name} chop {chop.stage}: {error}")
                continue
            self.add(OTHER if row.stage is None else str(row.stage), row)
