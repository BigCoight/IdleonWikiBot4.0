"""The fishing pools."""

from __future__ import annotations

from idleonwikibot.models.world_2.fishing.fish_pool import FishingPoolEntry
from idleonwikibot.models.world_2.fishing.fish_pool_lists import FishPoolLists
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import KeyedSection
from idleonwikibot.repos._core.places import Place

#: The six parallel lists a pool is made of, in the order the section holds them.


class FishingPoolRepo(Repository[FishingPoolEntry]):
    """`FishPools`, keyed by the fish's internal name.

    Keyed by pool and slot. `FishEquinox` lists `Fish13` in all four of its
    slots and `MotherlodeFISH` lists `Fish14` in all four of its, differing only
    in what each slot requires -- **so the fish is not an identity.** Keying on
    it loses six of the twenty rows to the collision, silently.

    A fish keeps its internal name and no display name: `ItemDetailRepo` already
    resolves those, and a second copy is a second copy to drift.

    A pool is six parallel lists, not rows, so the *n*th entry of each makes one
    fish. Five of the six are the same length and the efficiency list is one
    shorter -- the first fish of a pool needs no efficiency -- so a zero is read
    in at the front rather than the lists being zipped short, which would drop
    the last fish of every pool.
    """

    pools = KeyedSection(FishPoolLists, "FishPools")
    place = Place("Fishing", plumbing=True)

    def build(self) -> None:
        for pool, lists in self.pools.items():
            # The first fish of a pool needs no efficiency, so its list may be one short.
            efficiency = list(lists.efficiency_required)
            if len(efficiency) == len(lists.fish) - 1:
                efficiency = [0, *efficiency]
            for index, fish in enumerate(lists.fish):
                self.add(
                    f"{pool}:{index}",
                    FishingPoolEntry(
                        fish=fish,
                        pool=pool,
                        slot=index,
                        exp_given=lists.exp_given[index],
                        damage_dealt=lists.damage_dealt[index],
                        efficiency_required=efficiency[index],
                        card_drop=lists.card_drop[index],
                        card_chance=lists.card_chance[index],
                    ),
                )
