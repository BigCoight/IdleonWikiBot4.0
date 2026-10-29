"""The breeding table's pets, by world."""

from __future__ import annotations

from idleonwikibot.models._core.plain_values import Texts
from idleonwikibot.models.world_4.breeding.breeding_pet_stat import BreedingPetStat
from idleonwikibot.overrides.constants import section_column
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import GroupedSection
from idleonwikibot.repos._core.names import NameSource
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.plumbing.game_lists.rando_list_repo import listed

#: The `RANDOlist` entry `BaseBreedChance` reads at a pet's unlock order.
DIVISORS = "base_chance_breeding_id"

#: Groups of `PetStats` that are worlds. Named rather than left as a bare
#: `break` at group seven, which says where to stop and not why.
WORLD_GROUPS = section_column(8)


class BreedingPetStatRepo(Repository[BreedingPetStat]):
    """`PetStats`, keyed by the monster the pet is bred from.

    The section holds nine groups. The first eight are worlds, six columns wide.
    **The ninth is a different table** -- 30 rows of four columns,
    `["ghost", "0", "2", "a"]` -- and nothing in the bundle says what it is, so
    it is left unread and asked about rather than forced into this model.
    """

    worlds = GroupedSection(Texts, "PetStats")
    place = Place("Breeding")
    names_from = NameSource.MONSTER

    def build(self) -> None:
        divisors = listed(self, DIVISORS) or []
        groups = self.worlds
        for group in groups[:WORLD_GROUPS]:
            world = group.position
            for position, row in group.rows.items():
                try:
                    pet = BreedingPetStat.from_row(row.values, world=world)
                    order = int(pet.unlock_order)
                    if 0 <= order < len(divisors):
                        pet.breed_chance_divisor = float(divisors[order])
                except ValueError as error:
                    self.version.problem(f"PetStats[{world}] row {position}: {error}")
                    continue
                self.add(str(pet.pet_id), pet)



        extra = len(groups) - WORLD_GROUPS
        if extra > 0:
            self.version.problem(
                f"PetStats holds {extra} group(s) past the {WORLD_GROUPS} worlds "
                f"-- {sum(len(g.rows) for g in groups[WORLD_GROUPS:])} row(s) of a "
                f"different width, left unread. See "
                f"reports/questions-for-the-developer.md."
            )

    def is_placeholder(self, key: str, value: BreedingPetStat) -> bool:
        """The game pads the table with rows whose pet is its blank, `_`.

        Worlds 5 to 8 are one padding row each and nothing else. Kept in the
        ordered view because the game indexes these groups by position, and out
        of the keyed one because several rows sharing the key `_` would collide
       .
        """
        return key == "_"
