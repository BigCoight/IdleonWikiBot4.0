"""One pet's row in the breeding table."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.columns import column as at
from idleonwikibot.models._core.types import Count, MaybeNumeric, Numeric, ShippedName


class BreedingPetStat(Model):
    """A pet, and the world whose group holds it.

Four of the five unnamed columns are answered by the developer's own
    notes, three of them as filler. The notes also say the gene type is
    *filled in via RandoLIST #55*, which is a 71-entry list of small numbers --
    **which of the two columns it fills is not stated and is not guessed here.**

    `world` is filled in by the repository: `PetStats` groups its rows by world
    and the group's position is the only thing that says which.
    """

    #: The monster the pet is bred from -- `mushG` is the Green Mushroom.
    pet_id: str = at(0)
    #: All four are numeric on real rows and the game's blank `_` on its padding
    #: ones, so they are `MaybeNumeric`: `None` says "no value" where coercing to
    #: 0 would invent one.
    #: The developer's notes: `Base Gene type`.
    base_gene_type: MaybeNumeric = at(1)
    #: The developer's notes: `Filler`. `2` on all 102 rows.
    filler_1: MaybeNumeric = at(2)
    #: The developer's notes: `Filler`. `10` on the 72 full rows and `a` on the 30 short ones.
    filler_2: MaybeNumeric = at(3)
    #: The developer's notes: `Filler`. `3` on all 72 full rows.
    filler_3: MaybeNumeric = at(4)
    unlock_order: Numeric = at(5)

    #: Which world's group the row sits in.
    world: Count
    #: The monster's shipped name.
    display_name: ShippedName = None
    #: What `BaseBreedChance` divides the pet's base chance by:
    #: `RANDOlist[54][unlock_order]`. `None` past the end of that list.
    breed_chance_divisor: float | None = None

    class Meta:
        width = 6
        match_on = "pet_id"
        hide = ("pet_id", "unlock_order")

    def render(self) -> str:
        return str(self.display_name or self.pet_id)
