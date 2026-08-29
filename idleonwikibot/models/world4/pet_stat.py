"""One pet's row in the breeding table."""

from __future__ import annotations

from idleonwikibot.models.base import Model
from idleonwikibot.models.base import column as at
from idleonwikibot.models.types import Count, MaybeNumeric, Numeric, ShippedName


class PetStat(Model):
    """A pet, and the world whose group holds it.

    Five of the six columns are unnamed and 3.0 did not name them either -- its
    model reads `petId, x1, x2, x3, x4, unlockOrder`. They keep neutral names
    here and are asked about in `reports/questions-for-the-developer.md`.

    `world` is filled in by the repository: `PetStats` groups its rows by world
    and the group's position is the only thing that says which.
    """

    #: The monster the pet is bred from -- `mushG` is the Green Mushroom.
    pet_id: str = at(0)
    #: All four are numeric on real rows and the game's blank `_` on its padding
    #: ones, so they are `MaybeNumeric`: `None` says "no value" where coercing to
    #: 0 would invent one.
    x1: MaybeNumeric = at(1)
    x2: MaybeNumeric = at(2)
    x3: MaybeNumeric = at(3)
    x4: MaybeNumeric = at(4)
    unlock_order: Numeric = at(5)

    #: Which world's group the row sits in.
    world: Count
    #: The monster's shipped name (decision 109).
    display_name: ShippedName = None

    class Meta:
        width = 6
        match_on = "pet_id"

    def render(self) -> str:
        return str(self.display_name or self.pet_id)
