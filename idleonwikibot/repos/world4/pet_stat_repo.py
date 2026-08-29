"""The breeding table's pets, by world."""

from __future__ import annotations

from idleonwikibot.models.world4.pet_stat import PetStat
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.names import NameSource

#: Groups of `PetStats` that are worlds. 3.0 stopped at the same place with
#: `if n > 7: break` and said nothing about why.
WORLD_GROUPS = 8


class PetStatRepo(Repository[PetStat]):
    """`PetStats`, keyed by the monster the pet is bred from.

    The section holds nine groups. The first eight are worlds, six columns wide.
    **The ninth is a different table** -- 30 rows of four columns,
    `["ghost", "0", "2", "a"]` -- and nothing in the bundle says what it is, so
    it is left unread and asked about rather than forced into this model. 3.0
    skipped it too, with a bare `break` and no comment.
    """

    sections = ("PetStats",)
    category = "Worlds/4"
    names_from = NameSource.MONSTER

    def build(self) -> None:
        groups = self.section()
        for world, rows in enumerate(groups[:WORLD_GROUPS]):
            for position, row in enumerate(rows):
                try:
                    pet = PetStat.from_row(row, world=world)
                except ValueError as error:
                    self.version.problem(f"PetStats[{world}] row {position}: {error}")
                    continue
                self.add(str(pet.pet_id), pet)



        extra = len(groups) - WORLD_GROUPS
        if extra > 0:
            self.version.problem(
                f"PetStats holds {extra} group(s) past the {WORLD_GROUPS} worlds "
                f"-- {sum(len(g) for g in groups[WORLD_GROUPS:])} row(s) of a "
                f"different width, left unread. See "
                f"reports/questions-for-the-developer.md."
            )

    def is_placeholder(self, key: str, value: PetStat) -> bool:
        """The game pads the table with rows whose pet is its blank, `_`.

        Worlds 5 to 8 are one padding row each and nothing else. Kept in the
        ordered view because the game indexes these groups by position, and out
        of the keyed one because several rows sharing the key `_` would collide
        (decision 9).
        """
        return key == "_"
