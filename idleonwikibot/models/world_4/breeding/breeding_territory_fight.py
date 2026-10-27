"""One battle in the pet arena."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import DisplayText, Numeric
from idleonwikibot.models.world_4.breeding.breeding_territory_enemy import (
    BreedingTerritoryEnemy,
)


class BreedingTerritoryFight(Model):
    """One pet arena battle and the five enemies in it.

    The enemies are five groups of four columns, starting at column 8.
    """

    image: str
    trek_req: Numeric
    fight_power: Numeric
    enemy_attack: Numeric
    battle_name: DisplayText
    enemies: list[BreedingTerritoryEnemy] = []
    #: The game's placeholder battle, named ``BRuh``: a sentinel, not a
    #: territory. No table draws it.
    placeholder: bool = False

    class Meta:
        match_on = "battle_name"

    def render(self) -> str:
        return self.battle_name
