"""One wave of the endless pet arena."""

from __future__ import annotations

from idleonwikibot.models.base import Model
from idleonwikibot.models.world4.territory_enemy import TerritoryEnemy


class InfiniteTerritory(Model):
    """One wave of the endless pet arena: five enemies and nothing else.

    The same four-column enemy groups as :class:`TerritoryFight`, but starting at
    column 0, because the row carries none of the battle's own details.
    """

    enemies: list[TerritoryEnemy] = []

    def render(self) -> str:
        return ", ".join(enemy.render() for enemy in self.enemies)
