"""One wave of the endless pet arena."""

from __future__ import annotations

from idleonwikibot.models.base import Model, column
from idleonwikibot.models.types import Numeric
from idleonwikibot.models.world4.breeding_territory_enemy import BreedingTerritoryEnemy


class BreedingInfiniteTerritory(Model):
    """One wave of the endless pet arena: up to five enemies and one more column.

    The same four-column enemy groups as :class:`TerritoryFight`, but starting at
    column 0, because the row carries none of the battle's own details.

    **The enemies' health is the shipped column, not what the arena fights.**
    The wave setup replaces it with a formula of the wave and the cycle for
    every real enemy.
    """

    enemies: list[BreedingTerritoryEnemy] = []
    #: Column 20. Unlabelled: `0` on every wave, and the wave setup does not
    #: read it.
    x1: Numeric = column(20)

    def render(self) -> str:
        return ", ".join(enemy.render() for enemy in self.enemies)
