"""The breedable pets."""

from __future__ import annotations

from idleonwikibot.models.world4.pet import Pet, ShinyBonus
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.misc.rando_list_repo import RandoListRepo
from idleonwikibot.repos.world4.pet_stat_repo import PetStatRepo


class PetRepo(Repository[Pet]):
    """Pets, keyed by the monster they are bred from -- the whole of a pet.

    No section of its own: this joins `PetStatRepo` to three `RANDOlist` entries
    that hold the shiny bonuses, and to the gene order.

    **The pet's world and shipped name are carried here too**, so a reader
    after a pet gets one row rather than two. The four columns nobody has named
    are not: they are addressed by the table and column they come from, and this
    repository has no table to address, so they stay on `PetStatRepo` -- which
    still publishes the breeding table on its own. Copied rather than read
    again, so the two cannot disagree.

    **Every hop is checked.** Indexing all four lists by a pet's unlock order --
    and the gene list by `unlockOrder - 1` -- with no bounds test means a pet
    added past the end of any of them takes another pet's bonus, or raises.
    """

    sections = ()
    category = "Worlds/4"

    stats: PetStatRepo
    rando: RandoListRepo

    def build(self) -> None:
        bonus_ids = self._list("shiny_bonus_index")
        descriptions = self._list("shiny_bonus")
        per_level = self._list("shiny_bonus_per_lvl")
        genes = self._list("pet_genetics_discoverability_order")

        for pet in self.stats.as_list:
            order = int(pet.unlock_order)
            self.add(
                str(pet.pet_id),
                Pet(
                    pet_id=pet.pet_id,
                    unlock_order=order,
                    gene_index=self._at(genes, order - 1),
                    shiny_bonus=self._shiny(
                        pet.pet_id, order, bonus_ids, descriptions, per_level
                    ),
                    # Copied across rather than resolved a second time: the
                    # breeding table is where these are read from and one
                    # reading of a value cannot disagree with itself.
                    world=pet.world,
                    display_name=pet.display_name,
                ),
            )

    def _list(self, name: str) -> list[str]:
        try:
            return [str(entry) for entry in self.rando.elements(name)]
        except KeyError:
            self.version.problem(
                f"RANDOlist has no entry named {name!r}, so that part of every "
                f"pet is unknown"
            )
            return []

    def _at(self, entries: list[str], position: int) -> int | None:
        """The entry at a position, or ``None`` where the list does not reach."""
        if not 0 <= position < len(entries):
            return None
        try:
            return int(entries[position])
        except ValueError:
            return None

    def _shiny(
        self,
        pet_id: str,
        order: int,
        ids: list[str],
        descriptions: list[str],
        per_level: list[str],
    ) -> ShinyBonus | None:
        """The pet's shiny bonus, or ``None`` where either hop falls short."""
        which = self._at(ids, order)
        if which is None:
            return None
        if not 0 <= which < min(len(descriptions), len(per_level)):
            self.version.problem(
                f"Pet {pet_id!r} names shiny bonus {which}, which the "
                f"{len(descriptions)}-entry bonus table has not got"
            )
            return None
        return ShinyBonus(
            index=which,
            description=descriptions[which],
            per_level=float(per_level[which]),
        )

    def is_placeholder(self, key: str, value: Pet) -> bool:
        """The padding rows `PetStatRepo` keeps for the empty worlds.

        Worlds 5 to 8 hold one row each whose pet is the game's blank `_`. They
        stay in the ordered view, where position is what the breeding table
        indexes, and out of the keyed one where they would collide.
        """
        return key == "_"
