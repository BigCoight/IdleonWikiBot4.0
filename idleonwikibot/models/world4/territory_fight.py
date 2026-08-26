"""Pet arena battles."""

from __future__ import annotations

from idleonwikibot.models.base import Model
from idleonwikibot.models.types import DisplayText, Numeric
from idleonwikibot.models.world4.territory_enemy import TerritoryEnemy


class TerritoryFight(Model):
    """One pet arena battle and the five enemies in it.

    The enemies are five groups of four columns, starting at column 8.
    """

    image: str
    trek_req: Numeric
    fight_power: Numeric
    enemy_attack: Numeric
    battle_name: DisplayText
    enemies: list[TerritoryEnemy] = []

    class Meta:
        match_on = "battle_name"

    def render(self) -> str:
        return self.battle_name


class InfiniteTerritory(Model):
    """One wave of the endless pet arena: five enemies and nothing else."""

    enemies: list[TerritoryEnemy] = []

    def render(self) -> str:
        return ", ".join(enemy.render() for enemy in self.enemies)
