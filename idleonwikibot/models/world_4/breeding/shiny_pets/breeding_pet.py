"""One breedable pet."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.bonus_face import BonusFace, counted
from idleonwikibot.models._core.common.level_curve import BonusCurved
from idleonwikibot.models._core.term_row import TermKey
from idleonwikibot.models._core.types import Count, DisplayText, Numeric, ShippedName


class BreedingShinyBonus(BonusCurved):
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
        match_on = "index"
        hide = ("index",)

    def render(self) -> str:
        return f"{self.description} ({self.per_level}/level)"

    #: The bonus is the level times this.
    level_times: ClassVar[str] = "per_level"


class BreedingPet(Model):
    """A pet: the monster it is bred from, its statistics, its gene and its shiny bonus.

    **Everything the game says about a pet, on one row.** Two tables describe
    the same 68 pets -- the breeding table has the statistics and the world, and
    three `RANDOlist` entries have the shiny bonus -- and neither is readable on
    its own. `BreedingPetStatRepo` still publishes the breeding table by itself, for a
    reader who wants that table and not the joins.

    **The breeding table's four unnamed columns are deliberately not carried
    here.** A column nobody has named is addressed by the table and the position
    it comes from, and this repository reads no table -- so a copy of them here
    would be an open question with no address, asked twice. They stay on
    `PetStat`, where the question can name `PetStats` and a column number.
    """

    pet_id: str
    unlock_order: Count
    #: Which gene the pet has, by position in `BreedingGeneRepo`.
    gene_index: Count | None = None
    shiny_bonus: BreedingShinyBonus | None = None

    #: Which world's group of the breeding table the pet sits in.
    world: Count = 0
    #: The monster's shipped name.
    display_name: ShippedName = None

    class Meta:
        match_on = "pet_id"
        hide = ("gene_index", "pet_id", "unlock_order")

    def render(self) -> str:
        return str(self.pet_id)

    def bonus_face(self, slot: int | None, text: str) -> BonusFace:
        """A pet's shiny bonus."""
        return BonusFace(name=self.display_name, text=text, curve=counted(self.shiny_bonus.bonus_curve if self.shiny_bonus else None))

    def term_keys(self) -> list[tuple[TermKey, int | None]]:
        """The key a stat formula's term finds the pet by: its shiny bonus's index."""
        return [] if self.shiny_bonus is None else [(self.shiny_bonus.index, None)]

    def term_text(self, slot: int | None) -> str:
        """The words a stat formula's term reads of the pet: its shiny bonus's."""
        return "" if self.shiny_bonus is None else str(self.shiny_bonus.description)
