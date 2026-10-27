"""One rarity of egg."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, Numeric


class BreedingEggRarity(Model):
    """What an egg's rarity multiplies, from the terms of the game's breeding rules.

    The game names no rarity: an egg's rarity is the number in its slot,
    ``Breeding[0][slot]``, from 1.
    """

    rarity: Count
    #: ``Math.pow(1.85, rarity)``, the rarity's factor on the Breeding EXP an
    #: egg gives.
    exp_multiplier: Numeric
    #: The rarity's factor on the power of the pet it hatches
    #: (``Breeding("PetQTYonBreed")``).
    power_multiplier: Numeric
    #: The chance, as the game writes it, that the egg rises a rarity when a
    #: new egg is laid, before the Breeding upgrade that multiplies it and with
    #: ``Breeding[2][5]`` at 0.
    rank_up_chance: Numeric
    #: ``Breeding("3rdMulti")``: the rarity's factor on the chance to breed the
    #: next pet. The breed chance's other factors are 1 for a new player.
    next_pet_multiplier: Numeric

    class Meta:
        match_on = "rarity"

    def render(self) -> str:
        return f"{self.rarity}: x{self.exp_multiplier:g} EXP, x{self.power_multiplier:g} power"
