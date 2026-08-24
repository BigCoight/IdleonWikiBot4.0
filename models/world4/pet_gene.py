"""Pet genes."""

from __future__ import annotations

from models.base import Model, column
from models.enums.ability_type import AbilityType
from models.types import DisplayText, Numeric


class PetGene(Model):
    """One breedable pet gene."""

    name: DisplayText = column(0)
    ability_type: AbilityType = column(1)
    x2: Numeric = column(2)
    lower_letter: str = column(3)
    upper_letter: str = column(4)
    description: DisplayText = column(5)
    combat_description: DisplayText = column(6)

    class Meta:
        width = 7
        match_on = "name"

    def render(self) -> str:
        return self.name
