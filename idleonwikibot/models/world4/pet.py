"""One breedable pet."""

from __future__ import annotations

from idleonwikibot.models.base import Model
from idleonwikibot.models.types import Count, DisplayText, Numeric


class ShinyBonus(Model):
    """The bonus a pet's shiny levels give.

    Reached in two hops: a pet's unlock order indexes a 70-long list of bonus
    ids, and that id indexes the 26-long table of bonus text and per-level
    value. Both hops are checked, because a pet whose unlock order runs past the
    first list would otherwise take a bonus belonging to nobody.
    """

    index: Count
    description: DisplayText
    per_level: Numeric

    class Meta:
        leaf = True
        match_on = "index"

    def render(self) -> str:
        return f"{self.description} ({self.per_level}/level)"


class Pet(Model):
    """A pet: the monster it is bred from, its gene, and its shiny bonus.

    The pet's own statistics stay in `PetStatRepo` and its gene in
    `PetGeneRepo`; this carries the ids and the shiny bonus, which exists
    nowhere else.
    """

    pet_id: str
    unlock_order: Count
    #: Which gene the pet has, by position in `PetGeneRepo`.
    gene_index: Count | None = None
    shiny_bonus: ShinyBonus | None = None

    class Meta:
        match_on = "pet_id"

    def render(self) -> str:
        return str(self.pet_id)
