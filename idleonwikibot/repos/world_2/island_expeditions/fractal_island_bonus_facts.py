"""Fractal Island's bonuses, from the island's screen."""

from __future__ import annotations

from idleonwikibot.facts.world_2.island_expeditions.fractal_island import FRACTAL_ISLAND
from idleonwikibot.models.world_2.island_expeditions.fractal_island_bonus import (
    FractalIslandBonus,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place


class FractalIslandBonusFacts(Repository[FractalIslandBonus]):
    """One row per bonus, keyed by its place from 0, as ``RandomEvent("FractalIslandBonus", t)`` reads it."""

    place = Place("Island Expeditions")

    def build(self) -> None:
        fact = self.fact(FRACTAL_ISLAND)
        if fact is None:
            return
        for index, one in enumerate(fact.bonuses):
            self.add(str(index), FractalIslandBonus(index=index, text=one.text, hours=one.hours))
