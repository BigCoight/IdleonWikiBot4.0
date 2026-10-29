"""The fishing pools."""

from __future__ import annotations

from idleonwikibot.models._core.plain_values import TextRows
from idleonwikibot.models.world_2.fishing.fish_pool import FishingPoolEntry
from idleonwikibot.overrides.constants import section_column
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import KeyedSection
from idleonwikibot.repos._core.places import Place

#: The six parallel lists a pool is made of, in the order the section holds them.
FISH = section_column(0)
EXP = section_column(1)
DAMAGE = section_column(2)
EFFICIENCY = section_column(3)
CARD = section_column(4)
CARD_CHANCE = section_column(5)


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

    pools = KeyedSection(TextRows, "FishPools")
    place = Place("Fishing", plumbing=True)

    def build(self) -> None:
        for pool, held in self.pools.items():
            lists = held.values
            if len(lists) != CARD_CHANCE + 1:
                self.version.problem(
                    f"FishPools[{pool}] holds {len(lists)} list(s); a pool is "
                    f"{CARD_CHANCE + 1}"
                )
                continue
            efficiency: list[str | int] = list(lists[EFFICIENCY])
            if len(efficiency) == len(lists[FISH]) - 1:
                efficiency = [0, *efficiency]
            for index, fish in enumerate(lists[FISH]):
                self.add(
                    f"{pool}:{index}",
                    FishingPoolEntry.model_validate({
                        "fish": fish,
                        "pool": pool,
                        "slot": index,
                        "exp_given": lists[EXP][index],
                        "damage_dealt": lists[DAMAGE][index],
                        "efficiency_required": efficiency[index],
                        "card_drop": lists[CARD][index],
                        "card_chance": lists[CARD_CHANCE][index],
                    }),
                )
