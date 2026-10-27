"""Pet genes."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.columns import column
from idleonwikibot.models._core.types import DisplayText, Numeric
from idleonwikibot.models.world_4.breeding.ability_type import AbilityType


class BreedingGene(Model):
    """One breedable pet gene."""

    name: DisplayText = column(0)
    ability_type: AbilityType = column(1)
    #: Seconds the gene's ability charges for at the base fill rate: the meter fills by
    #: 1/60 of the fill rate a frame and the ability fires once it reaches this.
    ability_cooldown: Numeric = column(2)
    lower_letter: str = column(3)
    upper_letter: str = column(4)
    description: DisplayText = column(5)
    combat_description: DisplayText = column(6)

    class Meta:
        width = 7
        match_on = "name"

    def render(self) -> str:
        return self.name
