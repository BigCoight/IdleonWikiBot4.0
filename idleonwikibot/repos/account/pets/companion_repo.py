"""Companion."""

from __future__ import annotations

import math

from idleonwikibot.facts.account.pets.companion_legacy_odds import COMPANION_LEGACY_ODDS
from idleonwikibot.models.account.pets.companion import Companion
from idleonwikibot.models.account.pets.companion_pool import CompanionPool
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.names import NameSource
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.account.pets.companion_bundle_repo import CompanionBundleRepo
from idleonwikibot.repos.account.pets.companion_odds_facts import CompanionOddsFacts
from idleonwikibot.repos.account.pets.companion_pool_repo import CompanionPoolRepo


class CompanionRepo(Repository[Companion]):
    """`CompanionDB`, joined to how each companion is come by.

    The row says what a companion does and what recycling it returns. It does
    not say how a player gets one, and that is in two other sections: the pools
    and lists of `CompanionSetsInfo`, and the Gem Shop bundles of
    `PetIDtoBundle`. Both are joined here **by the row's position**, because
    that is the only key either of them uses -- neither names a companion.

    A companion in no pool and no bundle keeps both empty. That is not a fault:
    the game defines 175 rows and gives a way to come by fewer.

    **The key is the internal name and one name is used twice.** `slimeB` is
    row 96, whose bonus reads *"Not officially in the game and may never be"*,
    and row 160, which is the real Glunko The Massive. The later row wins, which
    is the right one -- and the collision is reported rather than swallowed,
    because the two rows join to different pools and only one of them can.
    """

    sections = ("CompanionDB",)
    columns_from = "CompanionDB"
    place = Place("Pets")
    names_from = NameSource.MONSTER

    pools: CompanionPoolRepo
    bundles: CompanionBundleRepo
    odds: CompanionOddsFacts

    def build(self) -> None:
        for index, raw in enumerate(self.section()):
            try:
                row = Companion.from_row(raw)
            except ValueError as error:
                self.version.problem(f"CompanionDB row {index}: {error}")
                continue
            if self.contains(str(row.id)):
                self.version.problem(
                    f"CompanionDB row {index} repeats the name {row.id!r}; the "
                    f"later row wins and the earlier one's pool is not kept"
                )
                # `add` keeps the first row under a repeated key: the earlier
                # row gives up the key and stays in the ordered view.
                self._by_key.pop(str(row.id))
            pool = self.pools.of(index)
            sold = self.bundles.get(str(index))
            self.add(
                str(row.id),
                row.model_copy(
                    update={
                        "order": index,
                        "chances": self._chances(pool, index),
                        "pool": pool.order if pool else None,
                        "group": pool.name if pool else "",
                        "band": pool.band_of(index) if pool else None,
                        "bundle": sold.bundle if sold else "",
                    }
                ),
            )

    def _chances(self, pool: CompanionPool | None, member: int) -> list[float]:
        """This companion's pull chance per food tier, as a percentage.

        **The game runs two pricing systems and the pool says which.** Legacy
        gives every companion its own weight and scales it over five food
        tiers; the others split a band's share between the companions in it
        over four. Reading one with the other's numbers is wrong without
        looking wrong, which is what happened here once.

        Returns:
            Empty where the game says nothing -- a companion outside a pulled
            pool, or a pool whose odds were not read. **Not a zero**: nought is
            a companion that cannot be pulled, and this is one nobody has asked
            about.
        """
        if pool is None or not pool.is_pulled:
            return []
        if pool.weighted:
            return self._weighted(pool, member)
        band = pool.band_of(member)
        size = pool.band_size(band) if band is not None else 0
        if band is None or size <= 0:
            return []
        tiers = sorted(self.odds.items(), key=lambda pair: int(pair[0]))
        return [_shown(one.share(band) / size * 100) for _key, one in tiers]

    def _weighted(self, pool: CompanionPool, member: int) -> list[float]:
        """A weighted banner's chances, which are per companion rather than per band."""
        odds = self.fact(COMPANION_LEGACY_ODDS)
        if odds is None or member not in pool.members:
            return []
        table = odds.table(pool.bands_of())
        if not table:
            return []
        return [_shown(one) for one in table[member - pool.members[0]]]


def _shown(percent: float) -> float:
    """A chance the way the game prints it.

    **The game floors rather than rounds**: its screen computes
    ``Math.floor(x * 1e4) / 100``, which is why King Doot reads 0.28% and not
    the 0.29% that rounding 0.2857 gives. Rounding here left every third value
    a hundredth above the wiki and the game alike.
    """
    return math.floor(percent * 100) / 100
