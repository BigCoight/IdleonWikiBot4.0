"""The Arena's wave-rank bonuses."""

from __future__ import annotations

from idleonwikibot.facts.world_4.breeding.pet_arena.crucible_rules import CRUCIBLE_RULES
from idleonwikibot.models._core.plain_values import Texts
from idleonwikibot.models.world_4.breeding.pet_arena.breeding_arena_bonus import (
    BreedingArenaBonus,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.section import Section
from idleonwikibot.repos.plumbing.game_lists.rando_list_repo import RandoListRepo

#: The `RANDOlist` entry holding the round each bonus unlocks at, by rank.
ROUNDS = "round_for_pet_unlock_bonus"
#: The `RANDOlist` entry holding the round each Crucible bonus unlocks at.
CRUCIBLE_ROUNDS = "round_for_crucible_unlock_bonus"


class BreedingArenaBonusRepo(Repository[BreedingArenaBonus]):
    """`LabMainBonusDESC`, keyed by rank.

    Shares a section family with `LabBonusRepo` but not a section: the lab reads
    `LabMainBonus`, this reads the parallel `...DESC` list. Keyed by the number
    rather than by the text, because two ranks may describe the same bonus at
    different sizes and the number is what the game indexes.

    **The list holds the Arena's bonuses, then the Crucible Mode's** (1.23): the
    ranks past the Arena's rounds are the Crucible's, each at the round
    ``CRUCIBLE_ROUNDS`` gives. A build without the ``crucible_rules`` fact has
    every bonus in the Arena.
    """

    descriptions = Section(Texts, "LabMainBonusDESC", one=True)
    place = Place("Breeding", "Pet Arena")
    #: It reaches other repositories through the loader.
    source = "derived"
    facts_optional = True

    def build(self) -> None:
        # Loaded only where the build has the list: an older build lacks it,
        # and its bonuses simply have no rounds.
        rounds: list[int] = []
        if self.version.has_section("RANDOlist"):
            try:
                rounds = [int(float(one)) for one in RandoListRepo.load(self.version).elements(ROUNDS)]
            except KeyError:
                self.version.problem(f"RANDOlist has no entry named {ROUNDS!r}; the Arena bonuses have no rounds")
        crucible: list[int] = []
        if self.fact(CRUCIBLE_RULES) is not None and self.version.has_section("RANDOlist"):
            try:
                crucible = [int(float(one)) for one in RandoListRepo.load(self.version).elements(CRUCIBLE_ROUNDS)]
            except KeyError:
                self.version.problem(f"RANDOlist has no entry named {CRUCIBLE_ROUNDS!r}; the Crucible bonuses have no rounds")
        arena = len(rounds)
        for rank, description in enumerate(self.descriptions.values):
            past = bool(crucible) and rank >= arena
            at = rank - arena if past else rank
            by_round = crucible if past else rounds
            self.add(
                str(rank),
                BreedingArenaBonus(rank=rank, description=description,
                                   round=by_round[at] if at < len(by_round) else None, crucible=past),
            )
