"""Grandfrog's frog parts."""

from __future__ import annotations

from idleonwikibot.facts.world_1.dungeons.frog_cauldron import FROG_CAULDRON
from idleonwikibot.models.world_1.dungeons.frog_part import FrogPart
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place


class FrogPartFacts(Repository[FrogPart]):
    """``_customblocks.frog_cauldron``'s parts, keyed by the part's item id.

    See :mod:`facts.world_1.dungeons.frog_cauldron` for where each column is read.
    """
    place = Place("Dungeons")

    def build(self) -> None:
        found = self.fact(FROG_CAULDRON)
        if found is None:
            return
        for part in found.parts:
            try:
                row = FrogPart.model_validate(part)
            except ValueError as error:
                self.version.problem(f"{FROG_CAULDRON.name} part {part.part}: {error}")
                continue
            self.add(row.item, row)
