"""Pet genes."""

from __future__ import annotations

from idleonwikibot.models.base import Model, column
from idleonwikibot.models.enums.ability_type import AbilityType
from idleonwikibot.models.types import DisplayText, Numeric


class PetGene(Model):
    """One breedable pet gene.

    In a pet battle a gene's ability fires when its timer reaches column 2, and
    the timer restarts at 0.3 of it, so column 2 is the ability's
    :attr:`cooldown`.
    """

    name: DisplayText = column(0)
    ability_type: AbilityType = column(1)
    #: The seconds between the ability's uses in a pet battle.
    cooldown: Numeric = column(2)
    lower_letter: str = column(3)
    upper_letter: str = column(4)
    description: DisplayText = column(5)
    combat_description: DisplayText = column(6)

    class Meta:
        width = 7
        match_on = "name"

    def render(self) -> str:
        return self.name
