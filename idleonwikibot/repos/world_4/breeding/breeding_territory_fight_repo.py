"""Pet arena battles."""

from __future__ import annotations

from idleonwikibot.models._core.plain_values import Texts
from idleonwikibot.models.world_4.breeding.breeding_territory_enemy import (
    enemies_from_row,
)
from idleonwikibot.models.world_4.breeding.breeding_territory_fight import (
    BreedingTerritoryFight,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import Section
from idleonwikibot.repos._core.places import Place


class BreedingTerritoryFightRepo(Repository[BreedingTerritoryFight]):
    territories = Section(Texts, "TerritoryInfo")
    place = Place("Breeding")

    #: The battle's own details come first; enemies start after them.
    ENEMY_START = 8
    #: The name the game gives its placeholder battle (row 14 in 1.22, the only
    #: one with an enemy attack): a sentinel, not a territory.
    PLACEHOLDER = "BRuh"

    def build(self) -> None:
        for index, territory in self.territories.items():
            row = territory.values
            try:
                fight = BreedingTerritoryFight.model_validate({
                    "image": row[0],
                    "trek_req": row[1],
                    "fight_power": row[2],
                    "enemy_attack": row[3],
                    "battle_name": row[4],
                    "enemies": enemies_from_row(row, self.ENEMY_START),
                    "placeholder": str(row[4]) == self.PLACEHOLDER,
                })
            except (ValueError, IndexError) as error:
                self.version.problem(f"TerritoryInfo row {index}: {error}")
                continue
            self.add(fight.battle_name, fight)
