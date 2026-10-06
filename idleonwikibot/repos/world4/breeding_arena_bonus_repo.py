"""The Arena's wave-rank bonuses."""

from __future__ import annotations

from idleonwikibot.models.world4.breeding_arena_bonus import BreedingArenaBonus
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.misc.rando_list_repo import RandoListRepo

#: The `RANDOlist` entry holding the round each bonus unlocks at, by rank.
ROUNDS = "round_for_pet_unlock_bonus"


class BreedingArenaBonusRepo(Repository[BreedingArenaBonus]):
    """`LabMainBonusDESC`, keyed by rank.

    Shares a section family with `LabBonusRepo` but not a section: the lab reads
    `LabMainBonus`, this reads the parallel `...DESC` list. Keyed by the number
    rather than by the text, because two ranks may describe the same bonus at
    different sizes and the number is what the game indexes.
    """

    sections = ("LabMainBonusDESC",)
    category = "Worlds/4"
    #: It reaches other repositories through the loader.
    source = "derived"

    def build(self) -> None:
        # Loaded only where the build has the list: an older build lacks it,
        # and its bonuses simply have no rounds.
        rounds: list[int] = []
        if self.version.has_section("RANDOlist"):
            try:
                rounds = [int(float(one)) for one in RandoListRepo.load(self.version).elements(ROUNDS)]
            except KeyError:
                self.version.problem(f"RANDOlist has no entry named {ROUNDS!r}; the Arena bonuses have no rounds")
        for rank, description in enumerate(self.section()):
            self.add(
                str(rank),
                BreedingArenaBonus(rank=rank, description=str(description),
                                   round=rounds[rank] if rank < len(rounds) else None),
            )
