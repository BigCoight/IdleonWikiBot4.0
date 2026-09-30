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
    #: Unread: nothing in the game reads column 20, which is `0` in all 50 rows.
    unread_column_20: Numeric = column(20, asked=True)
    #: The wave's enemies' health summed as the arena fights them, for cycle
    #: 0, 1, 2 and 3 of the fifty waves; empty for a build with no rule for it.
    hp_by_cycle: list[Numeric] = []

    def render(self) -> str:
        return ", ".join(enemy.render() for enemy in self.enemies)
